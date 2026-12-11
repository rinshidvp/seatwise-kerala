"""The school's setup (rooms, classes, teachers) and the exam timetable, as plain data.

A school sets this up once and saves it as a small "school file" (JSON) to
load again next exam - no database or login needed, and nothing about the
students leaves the teacher's computer except what they choose to print.

Pure functions only; Streamlit pages keep the dicts below in session state.
"""
import datetime as dt
import io
import json
from zipfile import BadZipFile

import pandas as pd

from pages._model import (
    Paper,
    Room,
    SchoolClass,
    Student,
    paper_key,
    parse_id_list,
    parse_numbers,
    parse_other_papers,
    roll_ids,
)

FILE_VERSION = 2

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
CLASS_COLUMNS = ["Class", "Division", "Strength", "Not writing", "Separate room"]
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
        "separate_room": "",          # room for students who need a separate room (CWSN / scribe)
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
        [{"Class": std, "Division": div, "Strength": n, "Not writing": "13" if (std, div) == ("9", "B") else "",
          "Separate room": "5" if (std, div) == ("10", "A") else ""}
         for std, ns in strengths.items() for div, n in zip("ABC", ns)],
        columns=CLASS_COLUMNS)
    school["teachers"] = [f"Teacher {i}" for i in range(1, 21)]
    school["separate_room"] = "116"
    return school


def _session_table(subjects: dict[str, str], other: dict[str, str] | None = None) -> pd.DataFrame:
    rows = []
    for std in ("8", "9", "10"):
        for div in "ABC":
            label = class_label(std, div)
            rows.append({"Class": label, "Writes today": std in subjects, "Paper": subjects.get(std, ""),
                         "Other papers": (other or {}).get(label, "")})
    return pd.DataFrame(rows, columns=EXAM_COLUMNS)


def example_exam() -> pd.DataFrame:
    """Second-language day: Std 8 writes Malayalam (some Hindi / Arabic), 9 writes Maths, 10 English."""
    return _session_table({"8": "Malayalam", "9": "Maths", "10": "English"}, {"8A": "Hindi: 30-36; Arabic: 37, 38"})


def example_timetable() -> dict:
    """Two days of a terminal exam - four sessions, so the duty chart has something to share out."""
    monday = dt.date(2026, 10, 12)
    tuesday = monday + dt.timedelta(days=1)
    sessions = [
        new_session(monday, "FN", example_exam()),
        new_session(monday, "AN", _session_table({"8": "English", "9": "Malayalam", "10": "Maths"},
                                                 {"9A": "Hindi: 31-35"})),
        new_session(tuesday, "FN", _session_table({"8": "Maths", "9": "English", "10": "Malayalam"},
                                                  {"10B": "Hindi: 33-40"})),
        new_session(tuesday, "AN", _session_table({"8": "Social Science", "10": "Physics"})),
    ]
    return {"name": "Second Terminal Examination", "sessions": sessions, "current": sessions[0]["id"], "mix": True}


def class_label(standard, division) -> str:
    return SchoolClass(str(standard).strip(), str(division).strip()).label


# ---------- Timetable: one exam, many sessions ----------

def new_session(date: dt.date, half: str, table: pd.DataFrame | None = None) -> dict:
    return {"id": f"{date.isoformat()}-{half}", "date": date, "session": half,
            "table": table if table is not None else pd.DataFrame(columns=EXAM_COLUMNS)}


def session_label(s: dict) -> str:
    """"Mon 12-10 · FN"."""
    return f"{s['date']:%a %d-%m} · {s['session']}"


def sort_sessions(sessions: list[dict]) -> list[dict]:
    return sorted(sessions, key=lambda s: (s["date"], s["session"] != "FN"))


def exam_to_data(exam: dict) -> dict:
    return {
        "name": exam.get("name", ""), "current": exam.get("current"), "mix": bool(exam.get("mix", True)),
        "sessions": [{"date": s["date"].isoformat(), "session": s["session"],
                      "table": s["table"].fillna("").to_dict("records")} for s in exam.get("sessions", [])],
    }


def exam_from_data(data: dict) -> dict:
    sessions = []
    for s in data.get("sessions", []):
        try:
            date = dt.date.fromisoformat(str(s.get("date")))
        except ValueError:
            continue
        half = "AN" if s.get("session") == "AN" else "FN"
        table = pd.DataFrame(s.get("table", []), columns=EXAM_COLUMNS)
        table["Writes today"] = table["Writes today"].map(lambda v: str(v).lower() in ("true", "1", "yes"))
        sessions.append(new_session(date, half, table))
    sessions = sort_sessions(sessions)
    ids = [s["id"] for s in sessions]
    current = data.get("current") if data.get("current") in ids else (ids[0] if ids else None)
    return {"name": str(data.get("name", "")), "sessions": sessions, "current": current,
            "mix": bool(data.get("mix", True))}


# ---------- Tables -> objects (each problem is one readable sentence) ----------

def _int(value, default=0) -> int:
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return default


def _text(value) -> str:
    return "" if value is None or pd.isna(value) else str(value)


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
        uses_admission = bool(admission_ids.get(sc.label))
        not_writing = _text(r.get("Not writing", ""))
        if uses_admission:
            skip = set(parse_id_list(not_writing))
            sc.ids = [i for i in admission_ids[sc.label] if i not in skip]
        else:
            strength = _int(r.get("Strength"))
            if strength < 1:
                problems.append(f"{sc.label}: strength must be at least 1.")
                continue
            try:
                sc.ids = roll_ids(strength, not_writing)
            except ValueError as e:
                problems.append(f"{sc.label} “Not writing”: {e}.")
                continue
        separate = _text(r.get("Separate room", ""))
        if separate.strip():
            try:
                wanted = parse_id_list(separate) if uses_admission else [str(n) for n in parse_numbers(separate)]
            except ValueError as e:
                problems.append(f"{sc.label} “Separate room”: {e}.")
                wanted = []
            unknown = [i for i in wanted if i not in sc.ids]
            if unknown:
                problems.append(f"{sc.label} “Separate room”: {', '.join(unknown)} not in this class.")
            sc.separate = [i for i in wanted if i in sc.ids]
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
            "Paper": _text(old["Paper"]) if old is not None else "",
            "Other papers": _text(old["Other papers"]) if old is not None else "",
        })
    return pd.DataFrame(rows, columns=EXAM_COLUMNS)


def build_papers(classes: list[SchoolClass], exam: pd.DataFrame) -> tuple[list[Paper], list[str]]:
    """This session's papers: every division of a standard writing the same subject shares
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
        subject = _text(r.get("Paper")).strip()
        if not subject:
            problems.append(f"{label}: type the paper (subject) it writes in this session, or untick “Writes”.")
            continue
        try:
            split = parse_other_papers(_text(r.get("Other papers")), sc.ids)
        except ValueError as e:
            problems.append(f"{label} “Other papers”: {e}.")
            continue
        moved = {sid: subj for subj, ids in split.items() for sid in ids}
        separate = set(sc.separate)
        for sid in sc.ids:
            key = paper_key(sc.standard, moved.get(sid, subject))
            papers.setdefault(key, Paper(key=key)).students.append(Student(label, sid, key, sid in separate))
    return list(papers.values()), problems



def detect_admission_clashes(papers: list[Paper], admission_ids: dict) -> list[str]:
    """Find students assigned to multiple papers in the same exam session."""

    assignments = {}
    class_admission_ids = {
        label: {str(i).strip().upper() for i in ids}
        for label, ids in admission_ids.items()
    }

    for paper in papers:
        for student in paper.students:
            sid = str(student.sid).strip().upper()

            # Ignore ordinary roll numbers.
            if sid not in class_admission_ids.get(student.class_label, ()):
                continue

            assignments.setdefault(sid, {}).setdefault(paper.key, set()).add(
                student.class_label
            )

    problems = []

    for sid, papers_for_student in assignments.items():
        if len(papers_for_student) > 1:
            details = "; ".join(
                f"{paper} ({', '.join(sorted(classes))})"
                for paper, classes in sorted(papers_for_student.items())
            )

            problems.append(
                f"Admission number {sid} is assigned to multiple papers: {details}."
            )

    return problems


# ---------- School file ----------

def to_file(school: dict, exam: dict | None = None) -> bytes:
    """The school file: the setup, plus the exam timetable when there is one."""
    data = {
        "app": "SeatWise Kerala", "version": FILE_VERSION,
        "name": school["name"], "profile": school["profile"], "per_bench": int(school["per_bench"]),
        "rooms": school["rooms"].fillna("").to_dict("records"),
        "classes": school["classes"].fillna("").to_dict("records"),
        "admission_ids": school.get("admission_ids", {}),
        "teachers": list(school.get("teachers", [])),
        "separate_room": school.get("separate_room", ""),
    }
    if exam and exam.get("sessions"):
        data["exam"] = exam_to_data(exam)
    return json.dumps(data, indent=1, ensure_ascii=False, default=str).encode("utf-8")


def to_excel_file(school: dict, exam: dict | None = None) -> bytes:
    """Writes the same school setup as an editable, multi-sheet Excel workbook."""
    data = json.loads(to_file(school, exam))
    settings = [
        {"Setting": "app", "Value": data["app"]},
        {"Setting": "version", "Value": data["version"]},
        {"Setting": "name", "Value": data["name"]},
        {"Setting": "profile", "Value": data["profile"]},
        {"Setting": "per_bench", "Value": data["per_bench"]},
        {"Setting": "separate_room", "Value": data["separate_room"]},
        {"Setting": "exam_name", "Value": (data.get("exam") or {}).get("name", "")},
        {"Setting": "exam_current", "Value": (data.get("exam") or {}).get("current", "")},
        {"Setting": "exam_mix", "Value": (data.get("exam") or {}).get("mix", True)},
    ]
    admissions = [
        {"Class": label, "Admission number": admission_id}
        for label, ids in data["admission_ids"].items()
        for admission_id in ids
    ]
    exam_rows = []
    if data.get("exam"):
        for session in data["exam"]["sessions"]:
            rows = session["table"] or [{}]
            for row in rows:
                exam_rows.append({
                    "Date": session["date"], "Session": session["session"],
                    "Class": row.get("Class", ""), "Writes today": row.get("Writes today", ""),
                    "Paper": row.get("Paper", ""), "Other papers": row.get("Other papers", ""),
                })

    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        pd.DataFrame(settings).to_excel(writer, sheet_name="SeatWise", index=False)
        pd.DataFrame(data["rooms"], columns=ROOM_COLUMNS).to_excel(writer, sheet_name="Rooms", index=False)
        pd.DataFrame(data["classes"], columns=CLASS_COLUMNS).to_excel(writer, sheet_name="Classes", index=False)
        pd.DataFrame({"Teacher": data["teachers"]}, columns=["Teacher"]).to_excel(
            writer, sheet_name="Teachers", index=False)
        pd.DataFrame(admissions, columns=["Class", "Admission number"]).to_excel(
            writer, sheet_name="Admission IDs", index=False)
        pd.DataFrame(exam_rows, columns=[
            "Date", "Session", "Class", "Writes today", "Paper", "Other papers",
        ]).to_excel(writer, sheet_name="Exam Sessions", index=False)
    return output.getvalue()


def from_file(raw: bytes) -> tuple[dict, dict | None]:
    """Reads a school file -> (school, exam timetable or None).
    Raises ValueError with a readable message if it isn't one."""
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
    school["classes"] = pd.DataFrame(data.get("classes", []), columns=CLASS_COLUMNS).fillna("")
    school["admission_ids"] = {str(k): [str(i) for i in v] for k, v in (data.get("admission_ids") or {}).items()}
    school["teachers"] = [str(t) for t in data.get("teachers", []) if str(t).strip()]
    school["separate_room"] = str(data.get("separate_room", "") or "")
    exam = exam_from_data(data["exam"]) if isinstance(data.get("exam"), dict) else None
    return school, exam


def from_excel_file(raw: bytes) -> tuple[dict, dict | None]:
    """Reads a SeatWise Excel workbook -> (school, exam timetable or None)."""
    try:
        sheets = pd.read_excel(io.BytesIO(raw), sheet_name=None, engine="openpyxl", dtype=str)
    except (BadZipFile, OSError, ValueError) as e:
        raise ValueError("This is not a valid SeatWise Excel school file (.xlsx).") from e

    required_sheets = {"SeatWise", "Rooms", "Classes", "Teachers", "Admission IDs", "Exam Sessions"}
    if not required_sheets.issubset(sheets):
        raise ValueError("This is not a SeatWise Excel school file. Download one from Step 01.")

    def table(sheet_name: str, columns: list[str]) -> pd.DataFrame:
        frame = sheets[sheet_name]
        if not set(columns).issubset(frame.columns):
            raise ValueError(f"The {sheet_name} sheet is missing required columns.")
        return frame[columns].fillna("")

    settings_table = table("SeatWise", ["Setting", "Value"])
    settings = dict(zip(settings_table["Setting"], settings_table["Value"]))
    if settings.get("app") != "SeatWise Kerala":
        raise ValueError("This is not a SeatWise Excel school file. Download one from Step 01.")

    admission_ids: dict[str, list[str]] = {}
    for _, row in table("Admission IDs", ["Class", "Admission number"]).iterrows():
        label, admission_id = _text(row["Class"]).strip(), _excel_id(row["Admission number"])
        if label and admission_id:
            admission_ids.setdefault(label, []).append(admission_id)

    grouped_sessions: dict[tuple[str, str], list[dict]] = {}
    for row_index, row in table(
        "Exam Sessions", ["Date", "Session", "Class", "Writes today", "Paper", "Other papers"],
    ).iterrows():
        if not _text(row["Date"]).strip():
            continue
        try:
            date = pd.to_datetime(row["Date"], errors="raise").date().isoformat()
        except (TypeError, ValueError) as e:
            raise ValueError("The Exam Sessions sheet contains an invalid date.") from e
        half = _text(row["Session"]).strip().upper()
        if half not in {"FN", "AN"}:
            raise ValueError(
                f"The Exam Sessions sheet needs FN or AN in the Session column at row {row_index + 2}."
            )
        session_rows = grouped_sessions.setdefault((date, half), [])
        label = _text(row["Class"]).strip()
        if label:
            session_rows.append({
                "Class": label,
                "Writes today": row["Writes today"],
                "Paper": _text(row["Paper"]),
                "Other papers": _text(row["Other papers"]),
            })

    exam = None
    if grouped_sessions:
        exam = {
            "name": _text(settings.get("exam_name")),
            "current": _text(settings.get("exam_current")),
            "mix": _excel_bool(settings.get("exam_mix", True)),
            "sessions": [
                {"date": date, "session": half, "table": rows}
                for (date, half), rows in grouped_sessions.items()
            ],
        }

    data = {
        "app": settings.get("app"),
        "version": settings.get("version", FILE_VERSION),
        "name": _text(settings.get("name")),
        "profile": _text(settings.get("profile")),
        "per_bench": settings.get("per_bench"),
        "separate_room": _text(settings.get("separate_room")),
        "rooms": table("Rooms", ROOM_COLUMNS).to_dict("records"),
        "classes": table("Classes", CLASS_COLUMNS).to_dict("records"),
        "teachers": [
            _text(value).strip()
            for value in table("Teachers", ["Teacher"])["Teacher"]
            if _text(value).strip()
        ],
        "admission_ids": admission_ids,
    }
    if exam:
        data["exam"] = exam
    return from_file(json.dumps(data, ensure_ascii=False, default=str).encode("utf-8"))


def _excel_id(value) -> str:
    if isinstance(value, (int, float)) and float(value).is_integer():
        return str(int(value))
    return _text(value).strip()


def _excel_bool(value) -> bool:
    if isinstance(value, bool):
        return value
    return _text(value).strip().lower() in ("true", "1", "yes")


def ids_from_upload(text: str) -> list[str]:
    """Admission numbers from a pasted list or an uploaded file's text."""
    return parse_id_list(text)
