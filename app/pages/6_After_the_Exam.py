import io

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from pages._outputs import INCIDENT_COLUMNS, absentee_frame, absentee_html
from pages._state import file_stem, heading, plan, session_picker
from pages._theme import hero_header, inject_theme

inject_theme()
hero_header("After the Exam", "Absentees and incidents for each session; the statement for the office.", step=6)

session = session_picker()
sid = session["id"]
current = plan()
if current is None:
    st.info("Generate the seating for this session in Step 04 first.")
    st.stop()

absent: set = st.session_state.setdefault("absentees", {}).setdefault(sid, set())
incidents: list = st.session_state.setdefault("incidents", {}).setdefault(sid, [])

with st.container(border=True):
    st.subheader("1. Absentees, room by room")
    st.caption("Pick the students marked absent on each room sheet. Type a roll number to search.")
    cols = st.columns(2)
    for i, rp in enumerate(current.rooms):
        codes = [s.code for s in rp.students]
        key = f"absent_{sid}_{rp.room.name}"
        # start from what was marked before (also after a page change); then the widget owns it
        st.session_state.setdefault(key, [c for c in codes if c in absent])
        with cols[i % 2]:
            chosen = st.multiselect(f"Room {rp.room.name} · {len(codes)} student{'s' if len(codes) != 1 else ''}",
                                    codes, key=key,
                                    placeholder="No absentees")
        absent.difference_update(codes)
        absent.update(chosen)

with st.container(border=True):
    st.subheader("2. Incidents (malpractice log)")
    st.caption("Anything the invigilator reported: copying, a phone, a chit, a student taken ill. "
               "It is printed with the statement, so there is a record of who sat where.")
    with st.form(f"incident_{sid}", clear_on_submit=True):
        i1, i2 = st.columns(2)
        room = i1.selectbox("Room", [rp.room.name for rp in current.rooms])
        everyone = [s.code for rp in current.rooms for s in rp.students]
        who = i2.selectbox("Student", ["-"] + everyone, help="Type a roll number to search")
        what = st.text_input("What happened", placeholder="e.g. found with a written chit")
        action = st.text_input("Action taken", placeholder="e.g. answer sheet taken, reported to HM")
        if st.form_submit_button("Add to the log"):
            if what.strip():
                incidents.append({"Room": room, "Student": "" if who == "-" else who,
                                  "What happened": what.strip(), "Action taken": action.strip()})
                st.rerun()
            else:
                st.warning("Write what happened first.")
    if incidents:
        st.dataframe(pd.DataFrame(incidents, columns=INCIDENT_COLUMNS), hide_index=True, width="stretch")
        if st.button("Remove the last entry"):
            incidents.pop()
            st.rerun()

with st.container(border=True):
    st.subheader("3. Absentee statement")
    df = absentee_frame(current, absent)
    st.dataframe(df, hide_index=True, width="stretch")
    st.markdown(f"**Present {int(df.Present.sum())} · Absent {int(df.Absent.sum())}** of {int(df.Strength.sum())}"
                + (f" · {len(incidents)} incident{'s' if len(incidents) > 1 else ''}" if incidents else ""))
    stem = f"{file_stem()}_{session['date']:%d-%m}_{session['session']}"
    report = absentee_html(current, heading(), absent, incidents)
    c1, c2 = st.columns(2)
    c1.download_button("Download statement (.html)", data=report.encode("utf-8"),
                       file_name=f"{stem}_Absentee_Statement.html", mime="text/html",
                       icon=":material/download:", width="stretch")
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Absentees")
        pd.DataFrame(incidents, columns=INCIDENT_COLUMNS).to_excel(writer, index=False, sheet_name="Incidents")
    c2.download_button("Download statement (.xlsx)", data=buffer.getvalue(),
                       file_name=f"{stem}_Absentee_Statement.xlsx",
                       mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                       icon=":material/download:", width="stretch")
    with st.expander("Preview", icon=":material/visibility:"):
        components.html(report, height=600, scrolling=True)
