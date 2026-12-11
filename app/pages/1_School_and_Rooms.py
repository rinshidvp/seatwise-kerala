import pandas as pd
import streamlit as st

from pages._model import parse_numbers
from pages._school import PROFILES, ROOM_COLUMNS, from_excel_file, from_file, to_excel_file, to_file
from pages._state import edit_table, exam, file_stem, load_example, renew, replace_school, rooms, school, wkey
from pages._theme import hero_header, inject_theme

inject_theme()
hero_header("School & Rooms", "Set up your school once. Save it, and load it again next exam.", step=1)
s = school()

with st.container(border=True):
    st.markdown("##### Already set up? Load your school file")
    load_col, example_col = st.columns([2, 1], vertical_alignment="bottom")
    with load_col:
        upload = st.file_uploader(
            "School file (.json or .xlsx)", type=["json", "xlsx"], key="school_file_upload",
            help="Excel uploads must be SeatWise workbooks. Download one below to get the supported format.",
        )
        if upload is not None and st.session_state.get("loaded_school_file") != upload.file_id:
            try:
                read_school_file = from_excel_file if upload.name.lower().endswith(".xlsx") else from_file
                replace_school(*read_school_file(upload.getvalue()))
                st.session_state.loaded_school_file = upload.file_id
                st.rerun()
            except ValueError as e:
                st.error(str(e))
        st.caption("Excel files must use the SeatWise workbook format; use the download below to create one.")
    with example_col:
        if st.button("Try an example school", icon=":material/school:", width="stretch"):
            load_example()
            st.rerun()

with st.container(border=True):
    st.subheader("1. Your school")
    name_col, type_col, bench_col = st.columns([2, 1.4, 1.2])
    s["name"] = name_col.text_input("School name", value=s["name"], placeholder="e.g. GHSS Kottarakkara")

    profile_key, bench_key = wkey("school_profile"), wkey("school_per_bench")

    def profile_changed():
        s["profile"] = st.session_state[profile_key]
        s["per_bench"] = PROFILES[s["profile"]]["per_bench"]
        st.session_state[bench_key] = s["per_bench"]

    # Widgets start from the stored school (also after a page change or loading a file)
    st.session_state.setdefault(profile_key, s["profile"])
    st.session_state.setdefault(bench_key, int(s["per_bench"]))
    type_col.selectbox("Type of institution", list(PROFILES), key=profile_key, on_change=profile_changed,
                       help="Only changes the words used and the default students per bench.")
    s["per_bench"] = bench_col.radio("Students per bench in the exam", [1, 2, 3], key=bench_key,
                                     horizontal=True,
                                     help="High schools usually seat 2 per bench, higher secondary 3. "
                                          "1 = single desks.")

with st.container(border=True):
    st.subheader("2. Exam rooms")
    st.caption("One row per classroom used for the exam. **Bench columns**: lines of benches side by side "
               "(most classrooms have 2). **Benches per column**: front to back. Rooms are filled in this order "
               "- put the rooms you prefer first.")
    with st.expander("Add many rooms at once", icon=":material/add:"):
        q1, q2, q3, q4 = st.columns([2, 1, 1, 1], vertical_alignment="bottom")
        names_text = q1.text_input("Room names", placeholder="101-110, Lab, Library",
                                   help="Ranges of numbers like 101-110 are expanded.")
        cols = q2.number_input("Bench columns", 1, 10, 2)
        rows = q3.number_input("Benches per column", 1, 30, 6)
        if q4.button("Add rooms", width="stretch"):
            new = []
            for part in [p.strip() for p in names_text.split(",") if p.strip()]:
                try:
                    nums = parse_numbers(part) if any(ch.isdigit() for ch in part) and "-" in part else None
                except ValueError:
                    nums = None
                new += [str(n) for n in nums] if nums else [part]
            if new:
                added = pd.DataFrame([{"Room": n, "Bench columns": cols, "Benches per column": rows} for n in new],
                                     columns=ROOM_COLUMNS)
                s["rooms"] = pd.concat([s["rooms"], added], ignore_index=True)
                renew("rooms_editor")
                st.rerun()
            else:
                st.warning("Type at least one room name.")
    s["rooms"] = edit_table(
        "rooms_editor", s["rooms"], num_rows="dynamic", hide_index=True, width="stretch",
        column_config={
            "Room": st.column_config.TextColumn(help="Room number or name, e.g. 101, Lab"),
            "Bench columns": st.column_config.NumberColumn(min_value=1, max_value=10, step=1, default=2,
                                                           help="Lines of benches side by side"),
            "Benches per column": st.column_config.NumberColumn(min_value=1, max_value=30, step=1, default=6,
                                                                help="Benches from front to back"),
        },
    )
    room_list, problems = rooms()
    for p in problems:
        st.warning(p)
    per = int(s["per_bench"])
    seats = sum(r.seats(per) for r in room_list)
    st.markdown(f"**{len(room_list)} rooms · {seats} seats** at {per} per bench")

    names = [r.name for r in room_list]
    none = "No separate room"
    separate_key = wkey("separate_room")
    st.session_state.setdefault(separate_key, s.get("separate_room") if s.get("separate_room") in names else none)
    if st.session_state[separate_key] not in [none, *names]:          # that room was removed above
        st.session_state[separate_key] = none
    chosen = st.selectbox("Separate room", [none, *names], key=separate_key,
                          help="For CWSN students, students with a scribe or extra time. Those marked in Step 02 sit "
                               "here, one per bench, with space for a scribe. No other students are put in this room.")
    s["separate_room"] = "" if chosen == none else chosen

with st.container(border=True):
    st.subheader("3. Teachers for invigilation (optional)")
    st.caption("One name per line. Step 05 shares them out over the rooms, for every session of the exam.")
    teachers = st.text_area("Teachers", value="\n".join(s.get("teachers", [])), height=140,
                            label_visibility="collapsed", placeholder="Anitha K\nRajesh P\n...")
    s["teachers"] = [t.strip() for t in teachers.replace(",", "\n").splitlines() if t.strip()]

with st.container(border=True):
    st.subheader("Save your school file")
    st.caption("Keeps rooms, classes, teachers and the exam timetable for next time. Nothing is stored online.")
    json_col, excel_col = st.columns(2)
    file_stem_name = file_stem()
    json_col.download_button(
        "Download JSON school file", data=to_file(s, exam()),
        file_name=f"{file_stem_name}_SeatWise.json", mime="application/json",
        icon=":material/download:",
    )
    excel_col.download_button(
        "Download Excel school file", data=to_excel_file(s, exam()),
        file_name=f"{file_stem_name}_SeatWise.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        icon=":material/download:",
    )
