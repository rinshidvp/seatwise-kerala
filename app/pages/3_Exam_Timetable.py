import datetime as dt

import pandas as pd
import streamlit as st

from pages._engine import extra_rooms_needed, natural_key
from pages._school import session_label
from pages._state import (
    add_session,
    admission_clashes,
    classes,
    current_session,
    delete_session,
    edit_table,
    exam,
    exam_table,
    papers,
    profile,
    renew,
    rooms,
    school,
    seat,
    sessions,
    set_current,
    wkey,
)
from pages._theme import hero_header, inject_theme

inject_theme()
hero_header("Exam Timetable", "Every session of the exam, and which paper each division writes in it.", step=3)
s, e, words = school(), exam(), profile()
class_list, _ = classes()

if not class_list:
    st.info("Add your classes in Step 02 first.")
    st.stop()

room_list, _ = rooms()
per = int(s["per_bench"])

with st.container(border=True):
    st.subheader("1. The exam")
    st.session_state.setdefault(wkey("exam_name"), e["name"])
    e["name"] = st.text_input("Exam name", key=wkey("exam_name"), placeholder="e.g. Second Terminal Examination")

with st.container(border=True):
    st.subheader("2. Sessions")
    st.caption("One row per session of the timetable. Set them up once; on each exam day pick the session "
               "and go to Step 04.")
    overview = []
    for sess in sessions():
        p, problems = papers(sess["id"])
        has_clash = bool(admission_clashes(p))
        dry = seat(sess["id"]) if p and not problems and room_list and not has_clash else None
        overview.append({
            "Session": session_label(sess),
            "Papers": ", ".join(sorted({q.key for q in p}, key=natural_key)) or "-",
            "Students": sum(q.count for q in p),
            "Rooms needed": ("Resolve admission clash" if has_clash else
                             "" if dry is None else ("not enough" if dry.unseated else str(len(dry.rooms)))),
        })
    st.dataframe(pd.DataFrame(overview), hide_index=True, width="stretch")
    with st.expander("Add a session", icon=":material/add:"):
        a1, a2, a3, a4 = st.columns([1.2, 1, 1.6, 1], vertical_alignment="bottom")
        new_date = a1.date_input("Date", value=current_session()["date"] + dt.timedelta(days=1), format="DD-MM-YYYY",
                                 key="new_session_date")
        new_half = a2.radio("Session", ["FN", "AN"], horizontal=True, key="new_session_half",
                            help="FN = forenoon, AN = afternoon")
        copy = a3.selectbox("Start from", ["Empty papers"] + [session_label(x) for x in sessions()],
                            key="new_session_copy", help="Copy the divisions and papers of another session")
        if a4.button("Add session", width="stretch"):
            source = next((x for x in sessions() if session_label(x) == copy), None)
            add_session(new_date, new_half, source)
            st.rerun()

current = current_session()
with st.container(border=True):
    by_label = {session_label(x): x["id"] for x in sessions()}
    labels = list(by_label)
    st.subheader("3. Papers for each session")
    head_col, del_col = st.columns([3, 1], vertical_alignment="bottom")
    chosen = head_col.selectbox("Session", labels, index=labels.index(session_label(current)))
    if by_label[chosen] != current["id"]:
        set_current(by_label[chosen])
        st.rerun()
    if del_col.button("Delete this session", disabled=len(labels) < 2, width="stretch"):
        delete_session(current["id"])
        st.rerun()
    st.caption("Tick the divisions writing in this session and type their paper. All divisions of a "
               f"{words['standard'].lower()} with the same paper share one question paper. "
               "**Other papers**: students of the division writing a different paper in this session, e.g. on a "
               "second-language day: `Hindi: 30-36; Arabic: 37, 38`.")
    with st.expander("Same paper for a whole " + words["standard"].lower(), icon=":material/bolt:"):
        standards = list(dict.fromkeys(sc.standard for sc in class_list))
        f1, f2, f3 = st.columns([1, 2, 1], vertical_alignment="bottom")
        pick = f1.selectbox(words["standard"], standards)
        subject = f2.text_input("Paper", placeholder=words["subject_example"], key="fill_subject")
        # Never disabled: a typed paper is only "applied" by the click itself, so a button
        # disabled until then would swallow the teacher's first click.
        if f3.button("Fill", width="stretch"):
            if not subject.strip():
                st.warning("Type the paper first.")
            else:
                table = exam_table()
                labels_now = {sc.label for sc in class_list if sc.standard == pick}
                table.loc[table["Class"].isin(labels_now), "Paper"] = subject.strip()
                table.loc[table["Class"].isin(labels_now), "Writes today"] = True
                current["table"] = table
                renew(f"exam_editor_{current['id']}")
                st.rerun()
    current["table"] = edit_table(
        f"exam_editor_{current['id']}", exam_table(), hide_index=True, width="stretch", num_rows="fixed",
        disabled=["Class"],
        column_config={
            "Class": st.column_config.TextColumn(words["standard"] + " / " + words["division"].lower()),
            "Writes today": st.column_config.CheckboxColumn("Writes", help="Untick divisions without an exam this session"),
            "Paper": st.column_config.TextColumn(help=f"Subject, e.g. {words['subject_example']}"),
            "Other papers": st.column_config.TextColumn(width="large",
                                                        help="Subject: roll numbers - e.g. Hindi: 30-36; Arabic: 37, 38"),
        },
    )

    paper_list, problems = papers()

    for p in problems:
        st.warning(p)

    clashes = admission_clashes(paper_list)

    for clash in clashes:
        st.error(f"🚨 EXAM CLASH DETECTED\n\n{clash}", icon="🚨")

    if paper_list:
        summary = pd.DataFrame(
            [{"Paper": p.key, "Divisions": ", ".join(dict.fromkeys(st_.class_label for st_ in p.students)),
              "Students": p.count} for p in sorted(paper_list, key=lambda p: natural_key(p.key))])
        st.dataframe(summary, hide_index=True, width="stretch")


with st.container(border=True):
    st.subheader("4. Seating rule")
    st.markdown(f"**{per} per bench** (change it in Step 01). Students writing the same paper never sit side by side.")
    st.session_state.setdefault(wkey("exam_mix"), bool(e["mix"]))
    e["mix"] = st.checkbox("Also try to give the student in front a different paper", key=wkey("exam_mix"),
                           help="Used whenever it costs no extra seats.")
    students = sum(p.count for p in paper_list)
    if not room_list:
        st.warning("Add exam rooms in Step 01.")
    elif clashes:
        st.info("Resolve this session’s admission clashes before checking room capacity.")
    elif students:
        seats = sum(r.seats(per) for r in room_list)
        extra = extra_rooms_needed(room_list, paper_list, per, e["mix"], s.get("separate_room", ""))
        if extra:
            st.error(f"Not enough room: {students} students, {seats} seats. About **{extra} more room"
                     f"{'s' if extra > 1 else ''}** like {room_list[-1].name} are needed - same-paper students "
                     f"can't share a bench, so some seats stay empty. Add rooms in Step 01.")
        else:
            st.success(f"Enough room for this session: {students} students, {seats} seats.")
