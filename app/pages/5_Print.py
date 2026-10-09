import datetime as dt

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from pages._outputs import (
    notice_board_html,
    paper_count_html,
    room_charts_html,
    room_sheets_html,
    seat_finder_html,
    workbook_bytes,
)
from pages._state import exam, file_stem, heading, plan, plan_is_stale, school
from pages._theme import hero_header, inject_theme

inject_theme()
hero_header("Print", "Everything the exam office prints - and a seat finder for students.", step=5)

current = plan()
if current is None:
    st.info("Generate the seating in Step 04 first.")
    st.stop()
if plan_is_stale():
    st.warning("Rooms, classes or papers changed after the seating was made - generate again in Step 04.")

s, e, h = school(), exam(), heading()
room_names = [rp.room.name for rp in current.rooms]


def auto_invigilators() -> dict[str, str]:
    """Teachers shared out over the rooms, starting at a different teacher each day so duties rotate."""
    teachers = s.get("teachers", [])
    if not teachers:
        return {r: "" for r in room_names}
    date = e.get("date") or dt.date.today()
    start = (date.toordinal() * 2 + (1 if e.get("session") == "AN" else 0)) % len(teachers)
    return {r: teachers[(start + i) % len(teachers)] if i < len(teachers) else "" for i, r in enumerate(room_names)}


# Downloads come first on screen, but are filled in after the invigilator table below is read
downloads_box = st.container(border=True)

with st.container(border=True):
    st.subheader("2. Invigilators")
    st.caption("Shown on the room sheets and in the Excel workbook. Type to change a name.")
    if not s.get("teachers"):
        st.caption("Add teachers in Step 01 to share them out automatically, or type names below.")
    elif len(s["teachers"]) < len(room_names):
        st.warning(f"{len(room_names)} rooms but {len(s['teachers'])} teachers - type names for the empty rooms.")
    signature = (tuple(room_names), tuple(s.get("teachers", [])), str(e.get("date")), e.get("session"))
    if st.session_state.get("invigilator_signature") != signature:
        st.session_state.invigilator_table = pd.DataFrame(
            [{"Room": r, "Invigilator": t} for r, t in auto_invigilators().items()])
        st.session_state.invigilator_signature = signature
        st.session_state.pop("invigilator_editor", None)
    table = st.data_editor(st.session_state.invigilator_table, key="invigilator_editor", hide_index=True,
                           use_container_width=True, disabled=["Room"], num_rows="fixed")
    invigilators = {str(r.Room): str(r.Invigilator or "") for r in table.itertuples()}

with downloads_box:
    st.subheader("1. Download and print")
    st.caption("Open an .html file in the browser and press **Ctrl + P** (on a phone: Share → Print). "
               "Each room prints on its own A4 page.")
    stem = file_stem()
    docs = [
        ("Room seating charts", "One page per room, as the invigilator sees it", "Room_Charts.html",
         room_charts_html(current, h)),
        ("Notice board", "Each class: which room, which roll numbers", "Notice_Board.html",
         notice_board_html(current, h)),
        ("Room sheets", "Question papers to take + attendance with signatures", "Room_Sheets.html",
         room_sheets_html(current, h, invigilators)),
        ("Question paper count", "Papers per room, for the packets", "Question_Paper_Count.html",
         paper_count_html(current, h)),
        ("Find my seat", "One offline page: type a roll number, see the seat. Share it on WhatsApp.",
         "Find_My_Seat.html", seat_finder_html(current, h)),
    ]
    grid = st.columns(3)
    for i, (title, note, file_name, content) in enumerate(docs):
        with grid[i % 3], st.container(border=True, key=f"doc-{i}"):
            st.markdown(f"**{title}**")
            st.caption(note)
            st.download_button("Download", data=content.encode("utf-8"), file_name=f"{stem}_{file_name}",
                               mime="text/html", key=f"dl-{i}", icon=":material/download:", use_container_width=True)
    with grid[len(docs) % 3], st.container(border=True, key="doc-xlsx"):
        st.markdown("**Excel workbook**")
        st.caption("Seating, notice board, paper counts and invigilators in one file")
        st.download_button("Download", data=workbook_bytes(current, invigilators), file_name=f"{stem}_Seating.xlsx",
                           mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                           key="dl-xlsx", icon=":material/download:", use_container_width=True)

with st.container(border=True):
    st.subheader("3. Preview")
    tabs = st.tabs([d[0] for d in docs])
    for tab, (_title, _note, _file, content) in zip(tabs, docs):
        with tab:
            components.html(content, height=720, scrolling=True)
