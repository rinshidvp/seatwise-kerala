"""The school's setup (rooms, classes, teachers) and today's exam, as plain data.

A school sets this up once and saves it as a small "school file" (JSON) to
load again next exam - no database or login needed, and nothing about the
students leaves the teacher's computer except what they choose to print.

Pure functions only; Streamlit pages keep the dicts below in session state.
"""
import json

import pandas as pd

from pages._model import (
    Paper,
    Room,
    SchoolClass,
    Student,
    paper_key,
    parse_id_list,
    parse_other_papers,
    roll_ids,
)

FILE_VERSION = 1

# Institution types: only words and defaults change - the engine is the same for all.
PROFILES = {
    "High School (Std 5-10)": {
        "per_bench": 2, "standard": "Class", "division": "Division", "id": "Roll No.",
        "standard_example": "8", "division_example": "A", "subject_example": "English",
    },
    "Higher Secondary (+1 / +2)": {
        "per_bench": 3, "standard": "Year", "division": "Batch", "id": "Roll No.",
        "standard_example": "+1", "division_example": "Science A", "subject_example": "Physics",
    },
    "College / Polytechnic": {
        "per_bench": 3, "standard": "Semester", "division": "Branch / Batch", "id": "Register No.",
        "standard_example": "S3", "division_example": "CSE A", "subject_example": "MAT201",
    },
}
DEFAULT_PROFILE = "High School (Std 5-10)"

ROOM_COLUMNS = ["Room", "Bench columns", "Benches per column"]
CLASS_COLUMNS = ["Class", "Division", "Strength", "Not writing"]
EXAM_COLUMNS = ["Class", "Writes today", "Paper", "Other papers"]


def empty_school() -> dict:
    return {
        "name": "",
        "profile": DEFAULT_PROFILE,
        "per_bench": PROFILES[DEFAULT_PROFILE]["per_bench"],
        "rooms": pd.DataFrame(columns=ROOM_COLUMNS),
        "classes": pd.DataFrame(columns=CLASS_COLUMNS),
        "admission_ids": {},          # class label -> [ids] when a class uses admission numbers
        "teachers": [],
    }


def example_school() -> dict:
    """A typical Kerala high school: 9 divisions of Std 8-10, 16 classrooms with
    two columns of 6 benches, 2 students per bench. Used by "Try an example"."""
    school = empty_school()
    school["name"] = "GHSS Example, Kollam"
    school["rooms"] = pd.DataFrame(
        [{"Room": f"{100 + i}", "Bench columns": 2, "Benches per column": 6} for i in range(1, 17)],
        columns=ROOM_COLUMNS)
    strengths = {"8": [38, 41, 36], "9": [40, 39, 37], "10": [42, 40, 38]}
    school["classes"] = pd.DataFrame(
        [{"Class": std, "Division": div, "Strength": n, "Not writing": "13" if (std, div) == ("9", "B") else ""}
         for std, ns in strengths.items() for div, n in zip("ABC", ns)],
        columns=CLASS_COLUMNS)
    school["teachers"] = [f"Teacher {i}" for i in range(1, 21)]
    return school


def example_exam() -> pd.DataFrame:
    """Second-language day: Std 8 writes Malayalam (some Hindi / Arabic), 9 writes Maths, 10 English."""
    subjects = {"8": "Malayalam", "9": "Maths", "10": "English"}
    rows = []
    for std in ("8", "9", "10"):
        for div in "ABC":
            other = "Hindi: 30-36; Arabic: 37, 38" if (std, div) == ("8", "A") else ""
            rows.append({"Class": class_label(std, div), "Writes today": True, "Paper": subjects[std], "Other papers": other})
    return pd.DataFrame(rows, columns=EXAM_COLUMNS)


def class_label(standard, division) -> str:
    return SchoolClass(str(standard).strip(), str(division).strip()).label


# ---------- Tables -> objects (each problem is one readable sentence) ----------

def _int(value, default=0) -> int:
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return default


def parse_rooms(df: pd.DataFrame) -> tuple[list[Room], list[str]]:
    rooms, problems, seen = [], [], set()
    for _, r in df.iterrows():
        name = str(r.get("Room", "") or "").strip()
        if not name or name.lower() == "nan":
            continue
        cols, rows = _int(r.get("Bench columns")), _int(r.get("Benches per column"))
        if name in seen:
            problems.append(f"Room {name} is listed twice - only the first is used.")
            continue
        if cols < 1 or rows < 1:
            problems.append(f"Room {name}: bench columns and benches per column must be at least 1.")
            continue
        seen.add(name)
        rooms.append(Room(name, cols, rows))
    return rooms, problems


def parse_classes(df: pd.DataFrame, admission_ids: dict) -> tuple[list[SchoolClass], list[str]]:
    classes, problems, seen = [], [], set()
    for _, r in df.iterrows():
        std, div = str(r.get("Class", "") or "").strip(), str(r.get("Division", "") or "").strip()
        if (not std or std.lower() == "nan") and (not div or div.lower() == "nan"):
            continue
        if div.lower() == "nan":
            div = ""
        sc = SchoolClass(std, div)
        if sc.label in seen:
            problems.append(f"{sc.label} is listed twice - only the first is used.")
            continue
        seen.add(sc.label)
        if admission_ids.get(sc.label):
            sc.ids = list(admission_ids[sc.label])
        else:
            strength = _int(r.get("Strength"))
            if strength < 1:
                problems.append(f"{sc.label}: strength must be at least 1.")
                continue
            not_writing = r.get("Not writing", "")
            not_writing = "" if pd.isna(not_writing) else str(not_writing)
            try:
                sc.ids = roll_ids(strength, not_writing)
            except ValueError as e:
                problems.append(f"{sc.label} “Not writing”: {e}.")
                continue
        classes.append(sc)
    return classes, problems


def exam_table_for(classes: list[SchoolClass], previous: pd.DataFrame | None = None) -> pd.DataFrame:
    """One row per class, keeping what was already typed for classes that still exist."""
    kept = {}
    if previous is not None and not previous.empty:
        kept = {str(r["Class"]): r for _, r in previous.iterrows()}
    rows = []
    for sc in classes:
        old = kept.get(sc.label)
        rows.append({
            "Class": sc.label,
            "Writes today": bool(old["Writes today"]) if old is not None else True,
            "Paper": (str(old["Paper"]) if old is not None and not pd.isna(old["Paper"]) else ""),
            "Other papers": (str(old["Other papers"]) if old is not None and not pd.isna(old["Other papers"]) else ""),
        })
    return pd.DataFrame(rows, columns=EXAM_COLUMNS)


def build_papers(classes: list[SchoolClass], exam: pd.DataFrame) -> tuple[list[Paper], list[str]]:
    """Today's papers: every division of a standard writing the same subject shares
    one paper ("8 · English"), so they are never seated side by side either."""
    by_label = {sc.label: sc for sc in classes}
    papers: dict[str, Paper] = {}
    problems = []
    for _, r in exam.iterrows():
        if not bool(r.get("Writes today")):
            continue
        label = str(r.get("Class"))
        sc = by_label.get(label)
        if sc is None:
            continue
        subject = "" if pd.isna(r.get("Paper")) else str(r.get("Paper")).strip()
        if not subject:
            problems.append(f"{label}: type the paper (subject) it writes today, or untick “Writes today”.")
            continue
        other = "" if pd.isna(r.get("Other papers")) else str(r.get("Other papers"))
        try:
            split = parse_other_papers(other, sc.ids)
        except ValueError as e:
            problems.append(f"{label} “Other papers”: {e}.")
            continue
        moved = {sid: subj for subj, ids in split.items() for sid in ids}
        for sid in sc.ids:
            key = paper_key(sc.standard, moved.get(sid, subject))
            papers.setdefault(key, Paper(key=key)).students.append(Student(label, sid, key))
    return list(papers.values()), problems


# ---------- School file ----------

def to_file(school: dict) -> bytes:
    data = {
        "app": "SeatWise Kerala", "version": FILE_VERSION,
        "name": school["name"], "profile": school["profile"], "per_bench": int(school["per_bench"]),
        "rooms": school["rooms"].fillna("").to_dict("records"),
        "classes": school["classes"].fillna("").to_dict("records"),
        "admission_ids": school.get("admission_ids", {}),
        "teachers": list(school.get("teachers", [])),
    }
    return json.dumps(data, indent=1, ensure_ascii=False, default=str).encode("utf-8")


def from_file(raw: bytes) -> dict:
    """Reads a school file. Raises ValueError with a readable message if it isn't one."""
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ValueError("This is not a SeatWise school file (it isn't valid JSON).")
    if not isinstance(data, dict) or data.get("app") != "SeatWise Kerala":
        raise ValueError("This is not a SeatWise school file.")
    school = empty_school()
    school["name"] = str(data.get("name", ""))
    school["profile"] = data.get("profile") if data.get("profile") in PROFILES else DEFAULT_PROFILE
    school["per_bench"] = _int(data.get("per_bench"), PROFILES[school["profile"]]["per_bench"]) or 2
    school["rooms"] = pd.DataFrame(data.get("rooms", []), columns=ROOM_COLUMNS)
    school["classes"] = pd.DataFrame(data.get("classes", []), columns=CLASS_COLUMNS)
    school["admission_ids"] = {str(k): [str(i) for i in v] for k, v in (data.get("admission_ids") or {}).items()}
    school["teachers"] = [str(t) for t in data.get("teachers", []) if str(t).strip()]
    return school


def ids_from_upload(text: str) -> list[str]:
    """Admission numbers from a pasted list or an uploaded file's text."""
    return parse_id_list(text)
