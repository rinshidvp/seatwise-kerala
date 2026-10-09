import datetime as dt

import pandas as pd
import streamlit as st

from pages._engine import extra_rooms_needed, natural_key
from pages._state import classes, edit_table, exam, exam_table, papers, profile, rooms, school
from pages._theme import hero_header, inject_theme

inject_theme()
hero_header("Today's Exam", "Which paper each division writes in this session.", step=3)
s, e, words = school(), exam(), profile()
class_list, _ = classes()

if not class_list:
    st.info("Add your classes in Step 02 first.")
    st.stop()

with st.container(border=True):
    st.subheader("1. The session")
    n_col, d_col, s_col = st.columns([2, 1, 1])
    st.session_state.setdefault("exam_name", e["name"])
    st.session_state.setdefault("exam_date", e["date"] or dt.date.today())
    st.session_state.setdefault("exam_session", e["session"])
    e["name"] = n_col.text_input("Exam name", key="exam_name", placeholder="e.g. First Terminal Examination")
    e["date"] = d_col.date_input("Date", key="exam_date", format="DD-MM-YYYY")
    e["session"] = s_col.radio("Session", ["FN", "AN"], key="exam_session", horizontal=True,
                               help="FN = forenoon, AN = afternoon")

with st.container(border=True):
    st.subheader("2. Papers")
    st.caption("Tick the divisions writing in this session and type their paper. All divisions of a "
               f"{words['standard'].lower()} with the same paper share one question paper. "
               "**Other papers**: students of the division writing a different paper today, e.g. on a "
               "second-language day: `Hindi: 30-36; Arabic: 37, 38`.")
    with st.expander("Same paper for a whole " + words["standard"].lower(), icon=":material/bolt:"):
        standards = list(dict.fromkeys(sc.standard for sc in class_list))
        f1, f2, f3 = st.columns([1, 2, 1], vertical_alignment="bottom")
        pick = f1.selectbox(words["standard"], standards)
        subject = f2.text_input("Paper", placeholder=words["subject_example"], key="fill_subject")
        if f3.button("Fill", use_container_width=True, disabled=not subject.strip()):
            table = exam_table()
            labels = {sc.label for sc in class_list if sc.standard == pick}
            table.loc[table["Class"].isin(labels), "Paper"] = subject.strip()
            table.loc[table["Class"].isin(labels), "Writes today"] = True
            e["table"] = table
            st.session_state.pop("exam_editor", None)
            st.rerun()
    e["table"] = edit_table(
        "exam_editor", exam_table(), hide_index=True, use_container_width=True, num_rows="fixed",
        disabled=["Class"],
        column_config={
            "Class": st.column_config.TextColumn(words["standard"] + " / " + words["division"].lower()),
            "Writes today": st.column_config.CheckboxColumn(help="Untick divisions without an exam this session"),
            "Paper": st.column_config.TextColumn(help=f"Subject, e.g. {words['subject_example']}"),
            "Other papers": st.column_config.TextColumn(width="large",
                                                        help="Subject: roll numbers - e.g. Hindi: 30-36; Arabic: 37, 38"),
        },
    )
    paper_list, problems = papers()
    for p in problems:
        st.warning(p)
    if paper_list:
        summary = pd.DataFrame(
            [{"Paper": p.key, "Divisions": ", ".join(dict.fromkeys(s.class_label for s in p.students)),
              "Students": p.count} for p in sorted(paper_list, key=lambda p: natural_key(p.key))])
        st.dataframe(summary, hide_index=True, use_container_width=True)

with st.container(border=True):
    st.subheader("3. Seating rule")
    per = int(s["per_bench"])
    st.markdown(f"**{per} per bench** (change it in Step 01). Students writing the same paper never sit side by side.")
    st.session_state.setdefault("exam_mix", bool(e["mix"]))
    e["mix"] = st.checkbox("Also try to give the student in front a different paper", key="exam_mix",
                           help="Used whenever it costs no extra seats.")
    room_list, _ = rooms()
    students = sum(p.count for p in paper_list)
    if not room_list:
        st.warning("Add exam rooms in Step 01.")
    elif students:
        seats = sum(r.seats(per) for r in room_list)
        extra = extra_rooms_needed(room_list, paper_list, per, e["mix"])
        if extra:
            st.error(f"Not enough room: {students} students, {seats} seats. About **{extra} more room"
                     f"{'s' if extra > 1 else ''}** like {room_list[-1].name} are needed - same-paper students "
                     f"can't share a bench, so some seats stay empty. Add rooms in Step 01.")
        else:
            st.success(f"Enough room: {students} students, {seats} seats.")
