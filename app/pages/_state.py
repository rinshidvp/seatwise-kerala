"""Everything a session keeps between steps, in one place.

Steps hand data to each other through st.session_state (no downloading and
re-uploading files between steps). The school part can be saved as a school
file and loaded next time; today's exam and the seating plan are per session.
"""
import datetime as dt
import re

import pandas as pd
import streamlit as st

from pages._engine import SeatingPlan, allocate
from pages._outputs import Heading
from pages._school import (
    PROFILES,
    build_papers,
    empty_school,
    exam_table_for,
    example_exam,
    example_school,
    parse_classes,
    parse_rooms,
)

EDITOR_KEYS = ("rooms_editor", "classes_editor", "exam_editor")
SETTING_KEYS = ("school_profile", "school_per_bench", "exam_name", "exam_date", "exam_session", "exam_mix")


def school() -> dict:
    if "school" not in st.session_state:
        st.session_state.school = empty_school()
    return st.session_state.school


def profile() -> dict:
    return PROFILES[school()["profile"]]


def exam() -> dict:
    if "exam" not in st.session_state:
        st.session_state.exam = {"name": "", "date": dt.date.today(), "session": "FN", "mix": True,
                                 "table": pd.DataFrame()}
    return st.session_state.exam


def reset_editors() -> None:
    """Make every table editor start again from the stored tables (after loading a file)."""
    for key in EDITOR_KEYS:
        st.session_state.pop(key, None)
        st.session_state.pop(f"{key}__base", None)
    for key in SETTING_KEYS:
        st.session_state.pop(key, None)


def replace_school(new_school: dict, new_exam_table: pd.DataFrame | None = None) -> None:
    st.session_state.school = new_school
    exam()["table"] = new_exam_table if new_exam_table is not None else pd.DataFrame()
    st.session_state.pop("plan", None)
    reset_editors()


def load_example() -> None:
    replace_school(example_school(), example_exam())
    e = exam()
    e["name"], e["session"] = "First Terminal Examination", "FN"


def edit_table(key: str, current: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """st.data_editor that survives page changes: it starts from the stored
    table whenever it is (re)created, and keeps its own edits while on the page."""
    base_key = f"{key}__base"
    if key not in st.session_state or base_key not in st.session_state:
        st.session_state[base_key] = current.copy()
    return st.data_editor(st.session_state[base_key], key=key, **kwargs)


def rooms():
    return parse_rooms(school()["rooms"])


def classes():
    return parse_classes(school()["classes"], school().get("admission_ids", {}))


def exam_table() -> pd.DataFrame:
    sc, _ = classes()
    return exam_table_for(sc, exam().get("table"))


def papers():
    sc, _ = classes()
    return build_papers(sc, exam_table())


def file_stem() -> str:
    """The school name made safe for file names: "GHSS Example, Kollam" -> "GHSS_Example_Kollam"."""
    return re.sub(r"[^A-Za-z0-9]+", "_", school()["name"]).strip("_") or "Exam"


def heading() -> Heading:
    e = exam()
    date = e.get("date")
    date_label = " · ".join(x for x in [date.strftime("%d-%m-%Y") if date else "", e.get("session", "")] if x)
    return Heading(school=school()["name"], exam=e.get("name", ""), date_label=date_label)


def inputs_signature() -> str:
    """Changes whenever anything the seating depends on changes."""
    r, _ = rooms()
    p, _ = papers()
    parts = [str(school()["per_bench"]), str(exam()["mix"])]
    parts += [f"{x.name}:{x.columns}x{x.rows}" for x in r]
    parts += [f"{q.key}:{','.join(s.code for s in q.students)}" for q in p]
    return "|".join(parts)


def generate() -> SeatingPlan:
    r, _ = rooms()
    p, _ = papers()
    plan = allocate(r, p, per_bench=int(school()["per_bench"]), mix_front_back=bool(exam()["mix"]))
    st.session_state.plan = plan
    st.session_state.plan_signature = inputs_signature()
    st.session_state.pop("absentees", None)
    for key in [k for k in st.session_state if str(k).startswith("absent_")]:
        st.session_state.pop(key, None)
    return plan


def plan() -> SeatingPlan | None:
    return st.session_state.get("plan")


def plan_is_stale() -> bool:
    return plan() is not None and st.session_state.get("plan_signature") != inputs_signature()
