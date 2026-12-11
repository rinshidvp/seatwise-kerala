"""Everything a session keeps between steps, in one place.

Steps hand data to each other through st.session_state (no downloading and
re-uploading files between steps). The school and the exam timetable can be
saved as a school file and loaded next time. The exam has several sessions
(FN / AN over days); every step works on the current session, and each session
keeps its own seating plan, absentees and incidents.
"""
import datetime as dt
import re

import pandas as pd
import streamlit as st

from pages._duty import SessionRooms, assign_duties, duty_frame
from pages._engine import SeatingPlan, allocate_school
from pages._model import Paper
from pages._outputs import Heading
from pages._school import (
    PROFILES,
    build_papers,
    detect_admission_clashes,
    empty_school,
    exam_table_for,
    example_school,
    example_timetable,
    new_session,
    parse_classes,
    parse_rooms,
    session_label,
    sort_sessions,
)


# ---------- Widget keys ----------
# Widgets whose value comes from stored data get a new key when that data is replaced
# (school file, example, rows added by a form): the browser keeps re-sending an old
# widget's last value, so only a new widget starts from the new data.

def wkey(name: str) -> str:
    """The current key of a data widget, e.g. "rooms_editor__v2__e1"."""
    versions = st.session_state.setdefault("widget_versions", {})
    return f"{name}__v{versions.get(name, 0)}__e{st.session_state.get('data_epoch', 0)}"


def renew(*names: str) -> None:
    """Give these widgets new keys, so they start again from the stored data."""
    versions = st.session_state.setdefault("widget_versions", {})
    for name in names:
        old = wkey(name)
        st.session_state.pop(old, None)
        st.session_state.pop(f"{old}__base", None)
        versions[name] = versions.get(name, 0) + 1


def edit_table(name: str, current: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """st.data_editor that survives page changes: it starts from the stored
    table whenever it is (re)created, and keeps its own edits while on the page."""
    key = wkey(name)
    base_key = f"{key}__base"
    if key not in st.session_state or base_key not in st.session_state:
        st.session_state[base_key] = current.copy()
    return st.data_editor(st.session_state[base_key], key=key, **kwargs)


# ---------- School ----------

def school() -> dict:
    if "school" not in st.session_state:
        st.session_state.school = empty_school()
    return st.session_state.school


def profile() -> dict:
    return PROFILES[school()["profile"]]


def rooms():
    return parse_rooms(school()["rooms"])


def classes():
    return parse_classes(school()["classes"], school().get("admission_ids", {}))


def file_stem() -> str:
    """The school name made safe for file names: "GHSS Example, Kollam" -> "GHSS_Example_Kollam"."""
    return re.sub(r"[^A-Za-z0-9]+", "_", school()["name"]).strip("_") or "Exam"


def replace_school(new_school: dict, new_exam: dict | None = None) -> None:
    """Load a school file or the example: everything after it starts again."""
    st.session_state.school = new_school
    st.session_state.exam = new_exam or {"name": "", "sessions": [], "current": None, "mix": True}
    for key in ("plans", "absentees", "incidents"):
        st.session_state.pop(key, None)
    st.session_state.data_epoch = st.session_state.get("data_epoch", 0) + 1   # every data widget starts fresh


def load_example() -> None:
    replace_school(example_school(), example_timetable())


# ---------- Exam timetable ----------

def exam() -> dict:
    if "exam" not in st.session_state:
        st.session_state.exam = {"name": "", "sessions": [], "current": None, "mix": True}
    e = st.session_state.exam
    if not e["sessions"]:                      # there is always a session to work on
        first = new_session(dt.date.today(), "FN")
        e["sessions"], e["current"] = [first], first["id"]
    return e


def sessions() -> list[dict]:
    return exam()["sessions"]


def current_session() -> dict:
    e = exam()
    return next((s for s in e["sessions"] if s["id"] == e["current"]), e["sessions"][0])


def session_by_id(sid: str | None) -> dict:
    return next((s for s in sessions() if s["id"] == sid), current_session())


def set_current(sid: str) -> None:
    exam()["current"] = sid


def add_session(date: dt.date, half: str, copy_from: dict | None = None) -> str:
    """Add a session (or pick it if it exists); optionally start from another session's papers."""
    e = exam()
    fresh = new_session(date, half, copy_from["table"].copy() if copy_from is not None else None)
    if not any(s["id"] == fresh["id"] for s in e["sessions"]):
        e["sessions"] = sort_sessions(e["sessions"] + [fresh])
    e["current"] = fresh["id"]
    return fresh["id"]


def delete_session(sid: str) -> None:
    e = exam()
    e["sessions"] = [s for s in e["sessions"] if s["id"] != sid]
    st.session_state.get("plans", {}).pop(sid, None)
    e["current"] = e["sessions"][0]["id"] if e["sessions"] else None


def exam_table(sid: str | None = None) -> pd.DataFrame:
    sc, _ = classes()
    return exam_table_for(sc, session_by_id(sid)["table"])


def papers(sid: str | None = None):
    sc, _ = classes()
    return build_papers(sc, exam_table(sid))


def admission_clashes(paper_list: list[Paper]) -> list[str]:
    return detect_admission_clashes(paper_list, school().get("admission_ids", {}))


def heading(sid: str | None = None) -> Heading:
    s = session_by_id(sid)
    return Heading(school=school()["name"], exam=exam().get("name", ""),
                   date_label=f"{s['date']:%d-%m-%Y} · {s['session']}")


# ---------- Seating plans, one per session ----------

def _settings() -> tuple[int, bool, str]:
    return int(school()["per_bench"]), bool(exam()["mix"]), str(school().get("separate_room", "") or "")


def inputs_signature(sid: str | None = None) -> str:
    """Changes whenever anything this session's seating depends on changes."""
    r, _ = rooms()
    p, _ = papers(sid)
    per, mix, separate = _settings()
    parts = [str(per), str(mix), separate]
    parts += [f"{x.name}:{x.columns}x{x.rows}" for x in r]
    parts += [f"{q.key}:{','.join(s.code + ('*' if s.separate else '') for s in q.students)}" for q in p]
    return "|".join(parts)


def seat(sid: str | None = None) -> SeatingPlan:
    """The seating for a session, without storing it (also used for dry runs)."""
    r, _ = rooms()
    p, _ = papers(sid)
    clashes = admission_clashes(p)
    if clashes:
        raise ValueError("Resolve exam clashes before generating seating: " + " ".join(clashes))
    per, mix, separate = _settings()
    return allocate_school(r, p, per_bench=per, mix_front_back=mix, separate_room=separate)


def generate(sid: str | None = None) -> SeatingPlan:
    sid = sid or current_session()["id"]
    result = seat(sid)
    st.session_state.setdefault("plans", {})[sid] = (result, inputs_signature(sid))
    st.session_state.setdefault("absentees", {}).pop(sid, None)
    for key in [k for k in st.session_state if str(k).startswith(f"absent_{sid}_")]:
        st.session_state.pop(key, None)
    return result


def plan(sid: str | None = None) -> SeatingPlan | None:
    stored = st.session_state.get("plans", {}).get(sid or current_session()["id"])
    # Do not surface or print a saved plan while its session has an admission clash.
    return stored[0] if stored and not admission_clashes(papers(sid)[0]) else None


def plan_is_stale(sid: str | None = None) -> bool:
    sid = sid or current_session()["id"]
    stored = st.session_state.get("plans", {}).get(sid)
    return stored is not None and (
        bool(admission_clashes(papers(sid)[0])) or stored[1] != inputs_signature(sid)
    )


# ---------- Invigilation duties for the whole exam ----------

def exam_duties() -> tuple[list[SessionRooms], dict, pd.DataFrame]:
    """Rooms used in every session (the generated plan, or a dry run when a session
    hasn't been generated yet) and the teachers shared out over them."""
    used = []
    for s in sessions():
        p, problems = papers(s["id"])
        if not p or problems or admission_clashes(p):
            continue
        current = plan(s["id"])
        result = current if current is not None and not plan_is_stale(s["id"]) else seat(s["id"])
        used.append(SessionRooms(s["id"], session_label(s), s["date"].isoformat(),
                                 tuple(rp.room.name for rp in result.rooms)))
    teachers = school().get("teachers", [])
    duties = assign_duties(used, teachers)
    return used, duties, duty_frame(used, duties, teachers)


# ---------- Session picker on Steps 04-06 ----------

def session_picker() -> dict:
    """A small "Session" chooser at the top of a step; returns the session in use."""
    by_label = {session_label(s): s["id"] for s in sessions()}
    labels = list(by_label)
    current = session_label(current_session())
    if len(labels) > 1:
        chosen = st.selectbox("Session", labels, index=labels.index(current), help="Change the timetable in Step 03.")
        if chosen != current:
            set_current(by_label[chosen])
            st.rerun()
    else:
        st.caption(f"Session: **{current}** - add more sessions in Step 03.")
    return current_session()
