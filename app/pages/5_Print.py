import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from pages._outputs import (
    door_sheets_html,
    duty_chart_html,
    notice_board_html,
    paper_count_html,
    room_charts_html,
    room_sheets_html,
    seat_finder_html,
    workbook_bytes,
)
from pages._state import (
    edit_table,
    exam_duties,
    file_stem,
    heading,
    plan,
    plan_is_stale,
    renew,
    school,
    session_picker,
)
from pages._theme import hero_header, inject_theme

inject_theme()
hero_header("Print", "Everything the exam office prints - and a seat finder for students.", step=5)

session = session_picker()
current = plan()
if current is None:
    st.info("Generate the seating for this session in Step 04 first.")
    st.stop()
if plan_is_stale():
    st.warning("Rooms, classes or papers changed after the seating was made - generate again in Step 04.")

s, h, sid = school(), heading(), session["id"]
room_names = [rp.room.name for rp in current.rooms]
_used, duties, chart = exam_duties()

# Downloads come first on screen, but are filled in after the invigilator table below is read
downloads_box = st.container(border=True)

with st.container(border=True):
    st.subheader("2. Invigilators for this session")
    st.caption("Taken from the duty chart below. Type a name to change it - it shows on the room sheets.")
    if not s.get("teachers"):
        st.caption("Add teachers in Step 01 to share them out automatically, or type names here.")
    proposed = pd.DataFrame([{"Room": r, "Invigilator": duties.get(sid, {}).get(r, "")} for r in room_names])
    signature = tuple(proposed.itertuples(index=False))
    if st.session_state.setdefault("duty_signature", {}).get(sid) != signature:
        st.session_state.duty_signature[sid] = signature
        renew(f"invigilators_{sid}")
    table = edit_table(f"invigilators_{sid}", proposed, hide_index=True, width="stretch",
                       disabled=["Room"], num_rows="fixed")
    invigilators = {str(r.Room): str(r.Invigilator or "") for r in table.itertuples()}
    if any(not v for v in invigilators.values()) and s.get("teachers"):
        st.warning("Some rooms have no teacher - more rooms than teachers. Type names for them.")

with st.container(border=True):
    st.subheader("3. Duty chart for the whole exam")
    if chart.empty:
        st.caption("Add teachers in Step 01 to get a duty chart for every session.")
    else:
        st.caption(f"Every session of the timetable. Duties are shared evenly (each teacher "
                   f"{chart.Duties.min()}-{chart.Duties.max()}), nobody gets both FN and AN of a day when others "
                   f"are free, and nobody gets the same room twice in a row.")
        st.dataframe(chart, hide_index=True, width="stretch")

with downloads_box:
    st.subheader("1. Download and print")
    st.caption("Open an .html file in the browser and press **Ctrl + P** (on a phone: Share → Print). "
               "Each room prints on its own A4 page.")
    stem = f"{file_stem()}_{session['date']:%d-%m}_{session['session']}"
    docs = [
        ("Room seating charts", "One page per room, as the invigilator sees it", "Room_Charts.html",
         room_charts_html(current, h)),
        ("Notice board", "Each class: which room, which roll numbers", "Notice_Board.html",
         notice_board_html(current, h)),
        ("Door sheets", "Big print for each room's door: classes and roll numbers inside", "Door_Sheets.html",
         door_sheets_html(current, h)),
        ("Room sheets", "Question papers to take + attendance with signatures", "Room_Sheets.html",
         room_sheets_html(current, h, invigilators)),
        ("Question paper count", "Papers per room, for the packets", "Question_Paper_Count.html",
         paper_count_html(current, h)),
        ("Find my seat", "One offline page: type a roll number, see the seat. Share it on WhatsApp.",
         "Find_My_Seat.html", seat_finder_html(current, h)),
    ]
    if not chart.empty:
        docs.append(("Duty chart", "Invigilators for every session of the exam", "Duty_Chart.html",
                     duty_chart_html(chart, h)))
    grid = st.columns(3)
    for i, (title, note, file_name, content) in enumerate(docs):
        with grid[i % 3], st.container(border=True, key=f"doc-{i}"):
            st.markdown(f"**{title}**")
            st.caption(note)
            st.download_button("Download", data=content.encode("utf-8"), file_name=f"{stem}_{file_name}",
                               mime="text/html", key=f"dl-{i}", icon=":material/download:", width="stretch")
    with grid[len(docs) % 3], st.container(border=True, key="doc-xlsx"):
        st.markdown("**Excel workbook**")
        st.caption("Seating, notice board, paper counts, invigilators and the duty chart in one file")
        st.download_button("Download", data=workbook_bytes(current, invigilators, chart),
                           file_name=f"{stem}_Seating.xlsx",
                           mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                           key="dl-xlsx", icon=":material/download:", width="stretch")

with st.container(border=True):
    st.subheader("4. Preview")
    tabs = st.tabs([d[0] for d in docs])
    for tab, (_title, _note, _file, content) in zip(tabs, docs):
        with tab:
            components.html(content, height=720, scrolling=True)
