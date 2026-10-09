import pandas as pd
import streamlit as st

from pages._school import CLASS_COLUMNS, ids_from_upload
from pages._state import classes, edit_table, profile, renew, school
from pages._theme import hero_header, inject_theme
from pages._xlsx_text import ids_from_file

inject_theme()
hero_header("Classes", "Every division that writes exams, with its strength. Roll numbers 1 to strength are used.",
            step=2)
s, words = school(), profile()

with st.container(border=True):
    st.subheader("1. Classes and divisions")
    st.caption("One row per division. **Not writing**: roll numbers to leave out (TC, long absent), "
               "like `13, 27-28` - or admission numbers, for a division that uses them.")
    with st.expander("Add all divisions of a class at once", icon=":material/add:"):
        a1, a2, a3, a4 = st.columns([1, 1.4, 1, 1], vertical_alignment="bottom")
        std = a1.text_input(words["standard"], placeholder=words["standard_example"])
        divs = a2.text_input(f"{words['division']}s", placeholder="A, B, C" if words["division_example"] == "A"
                             else words["division_example"], help="Separate with commas")
        strength = a3.number_input("Strength of each", 1, 200, 40)
        if a4.button("Add", width="stretch"):
            names = [d.strip() for d in divs.split(",") if d.strip()] or [""]
            if not std.strip():
                st.warning(f"Type the {words['standard'].lower()} first.")
            else:
                added = pd.DataFrame([{"Class": std.strip(), "Division": d, "Strength": strength, "Not writing": "", "Separate room": ""}
                                      for d in names], columns=CLASS_COLUMNS)
                s["classes"] = pd.concat([s["classes"], added], ignore_index=True)
                renew("classes_editor")
                st.rerun()
    s["classes"] = edit_table(
        "classes_editor", s["classes"], num_rows="dynamic", hide_index=True, width="stretch",
        column_config={
            "Class": st.column_config.TextColumn(words["standard"], help=f"e.g. {words['standard_example']}"),
            "Division": st.column_config.TextColumn(words["division"], help=f"e.g. {words['division_example']}"),
            "Strength": st.column_config.NumberColumn(min_value=0, max_value=300, step=1, default=40,
                                                      help="Students in the division (roll numbers 1 to this)"),
            "Not writing": st.column_config.TextColumn(help="Roll numbers to leave out, e.g. 13, 27-28"),
            "Separate room": st.column_config.TextColumn(
                help="CWSN / scribe students who sit in the separate room chosen in Step 01, e.g. 5, 12"),
        },
    )
    class_list, problems = classes()
    for p in problems:
        st.warning(p)
    if class_list:
        per_standard = {}
        for sc in class_list:
            per_standard[sc.standard] = per_standard.get(sc.standard, 0) + len(sc.ids)
        summary = " · ".join(f"{std}: {n}" for std, n in per_standard.items())
        st.markdown(f"**{len(class_list)} divisions · {sum(len(c.ids) for c in class_list)} students** ({summary})")

with st.container(border=True):
    st.subheader("2. Admission numbers instead of roll numbers (optional)")
    st.caption("For a division that should use admission numbers (or register numbers) on the charts: "
               "paste them, or upload the class list - any Excel/CSV/text file; the numbers are picked out.")
    labels = [c.label for c in class_list]
    ids_map = s.setdefault("admission_ids", {})
    if not labels:
        st.info("Add classes above first.")
    else:
        pick = st.selectbox("Division", labels, key="adm_division")
        pasted = st.text_area("Admission numbers", height=100, key=f"adm_text_{pick}",
                              placeholder="12034, 12035, 12041 ... or one per line")
        up = st.file_uploader("...or upload the class list", type=["csv", "xlsx", "txt"], key=f"adm_file_{pick}")
        found = list(dict.fromkeys(ids_from_upload(pasted) + ids_from_file(up)))
        b1, b2 = st.columns(2)
        if found:
            st.caption(f"Found **{len(found)}** numbers: {', '.join(found[:12])}{' ...' if len(found) > 12 else ''}")
        # Never disabled: pasted numbers are only "applied" by the click itself
        if b1.button(f"Use these for {pick}", width="stretch"):
            if not found:
                st.warning("Paste admission numbers or upload a class list first.")
            else:
                ids_map[pick] = found
                st.rerun()
        if b2.button(f"Back to roll numbers for {pick}", disabled=pick not in ids_map, width="stretch"):
            ids_map.pop(pick, None)
            st.rerun()
        using = {k: len(v) for k, v in ids_map.items() if k in labels}
        if using:
            st.markdown("Using admission numbers: " + ", ".join(f"**{k}** ({n})" for k, n in using.items()))
