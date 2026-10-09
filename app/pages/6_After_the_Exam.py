import io

import streamlit as st
import streamlit.components.v1 as components

from pages._outputs import absentee_frame, absentee_html
from pages._state import file_stem, heading, plan
from pages._theme import hero_header, inject_theme

inject_theme()
hero_header("After the Exam", "Mark who was absent in each room; get the absentee statement for the office.", step=6)

current = plan()
if current is None:
    st.info("Generate the seating in Step 04 first.")
    st.stop()

absent: set = st.session_state.setdefault("absentees", set())

with st.container(border=True):
    st.subheader("1. Absentees, room by room")
    st.caption("Pick the students marked absent on each room sheet. Type a roll number to search.")
    cols = st.columns(2)
    for i, rp in enumerate(current.rooms):
        codes = [s.code for s in rp.students]
        key = f"absent_{rp.room.name}"
        # start from what was marked before (also after a page change); then the widget owns it
        st.session_state.setdefault(key, [c for c in codes if c in absent])
        with cols[i % 2]:
            chosen = st.multiselect(f"Room {rp.room.name} · {len(codes)} students", codes, key=key,
                                    placeholder="No absentees")
        absent.difference_update(codes)
        absent.update(chosen)

with st.container(border=True):
    st.subheader("2. Absentee statement")
    df = absentee_frame(current, absent)
    st.dataframe(df, hide_index=True, use_container_width=True)
    st.markdown(f"**Present {int(df.Present.sum())} · Absent {int(df.Absent.sum())}** of {int(df.Strength.sum())}")
    stem = file_stem()
    report = absentee_html(current, heading(), absent)
    c1, c2 = st.columns(2)
    c1.download_button("Download statement (.html)", data=report.encode("utf-8"),
                       file_name=f"{stem}_Absentee_Statement.html", mime="text/html",
                       icon=":material/download:", use_container_width=True)
    buffer = io.BytesIO()
    df.to_excel(buffer, index=False, sheet_name="Absentees")
    c2.download_button("Download statement (.xlsx)", data=buffer.getvalue(),
                       file_name=f"{stem}_Absentee_Statement.xlsx",
                       mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                       icon=":material/download:", use_container_width=True)
    with st.expander("Preview", icon=":material/visibility:"):
        components.html(report, height=600, scrolling=True)
