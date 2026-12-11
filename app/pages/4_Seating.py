import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from pages._engine import SeatingPlan, check_plan
from pages._outputs import paper_count_frame, room_charts_html
from pages._state import (
    admission_clashes, generate, heading, papers, plan, plan_is_stale, rooms, school, session_picker,
)
from pages._theme import hero_header, inject_theme, stats_row

inject_theme()
hero_header("Seating", "Generate the seating for a session, check the rules, look at every room.", step=4)

session = session_picker()
paper_list, problems = papers()
room_list, _ = rooms()
clashes = admission_clashes(paper_list)
ready = bool(paper_list) and bool(room_list) and not problems and not clashes
if clashes:
    st.error("Resolve the exam clashes before generating seating. Check the admission IDs in Step 02 "
             "and paper assignments in Step 03.")
    for clash in clashes:
        st.error(clash)
if not room_list:
    st.info("Add exam rooms in Step 01 first.")
elif not paper_list or problems:
    st.info("Finish this session in Step 03 first: every division writing in it needs a paper.")

with st.container(border=True):
    current = plan()
    label = "Generate again" if current is not None else "Generate seating"
    if st.button(label, type="primary", disabled=not ready, icon=":material/event_seat:"):
        with st.spinner("Seating everyone..."):
            current = generate()
    if current is not None and plan_is_stale():
        st.warning("Rooms, classes or papers changed after this seating was made. Generate again to use them.")

current: SeatingPlan | None = plan()
if current is not None:
    students = [s for p in current.papers.values() for s in p.students]
    separate = school().get("separate_room", "")
    has_separate = bool(separate) and any(s.separate for s in students)
    # the separate room's spare seats are left for scribes on purpose - not "empty seats"
    normal = [rp for rp in current.rooms if not (has_separate and rp.room.name == separate)]
    empty = sum(rp.room.seats(current.per_bench) - len(rp.students) for rp in normal)
    stats_row([("Students seated", f"{current.seated} / {len(students)}"),
               ("Rooms used", f"{len(current.rooms)} / {len(room_list)}"),
               ("Empty seats", str(empty)),
               ("Papers", str(len(current.papers)))])
    if current.unseated:
        st.error(f"{len(current.unseated)} students have no seat - not enough rooms. Add rooms in Step 01 "
                 f"and generate again.")
    if has_separate:
        st.caption(f"Room **{separate}** is the separate room: students marked in Step 02 sit there one per bench, "
                   f"with space for a scribe (its spare seats are not counted as empty).")

    with st.container(border=True):
        st.markdown("##### Rule check")
        st.dataframe(pd.DataFrame(check_plan(current, students)), hide_index=True, width="stretch")

    with st.container(border=True):
        st.markdown("##### Rooms")
        names = [rp.room.name for rp in current.rooms]
        pick = st.selectbox("Room", names, key=f"seating_room_pick_{session['id']}")
        chosen = next(rp for rp in current.rooms if rp.room.name == pick)
        one_room = SeatingPlan(rooms=[chosen], unseated=[], per_bench=current.per_bench,
                               mix_front_back=current.mix_front_back, papers=current.papers)
        components.html(room_charts_html(one_room, heading()), height=760, scrolling=True)

    with st.container(border=True):
        st.markdown("##### Question papers per room")
        st.dataframe(paper_count_frame(current), hide_index=True, width="stretch")
