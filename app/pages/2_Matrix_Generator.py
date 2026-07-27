import streamlit as st
import pandas as pd
import io

st.set_page_config(page_title="Exam Seating Pro V7", layout="wide")
st.title("🎓 Smart Exam Seating Allocator (V7)")
st.markdown("Strict physical constraints with intelligent fallback and clean blank formatting.")

if 'student_data' not in st.session_state:
    st.session_state.student_data = pd.DataFrame(columns=["Department", "Division", "Subject", "Count"])

st.sidebar.header("1. Add Student Data")
st.sidebar.markdown("""
<style>
div[data-baseweb="tab-list"] {
    align-items: center;
    gap: 4px;
}
div[data-baseweb="tab-list"] button[data-baseweb="tab"] {
    height: 42px;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 0 12px;
    white-space: nowrap;
}
div[data-baseweb="tab-list"] button[data-baseweb="tab"] p {
    margin: 0;
    line-height: 1;
}
</style>
""", unsafe_allow_html=True)
tab1, tab2 = st.sidebar.tabs(["Bulk Upload 📁", "Manual Entry ✍️"])

with tab1:
    st.markdown("Required columns: **Department, Division, Subject, Count**")
    uploaded_file = st.file_uploader("Choose a file", type=['csv', 'xlsx'])
    if st.button("Process & Add Uploaded File"):
        if uploaded_file is not None:
            try:
                if uploaded_file.name.endswith('.csv'): df = pd.read_csv(uploaded_file)
                else: df = pd.read_excel(uploaded_file)
                
                expected_cols = ["Department", "Division", "Subject", "Count"]
                if all(col in df.columns for col in expected_cols):
                    st.session_state.student_data = pd.concat([st.session_state.student_data, df], ignore_index=True)
                    st.success("File added to pool.")
                    st.rerun() 
                else: st.error("Missing columns!")
            except Exception as e: st.error(f"Error reading file: {e}")
        else: st.warning("Please upload a file first.")

with tab2:
    with st.form("manual_entry_form", clear_on_submit=True):
        dept = st.text_input("Department (e.g., CS, ME)")
        div = st.text_input("Division/Class (e.g., A, B, C4)")
        subject = st.text_input("Subject Code (e.g., MAT101)")
        count = st.number_input("Number of Students", min_value=1, step=1)
        if st.form_submit_button("Add to Pool") and dept and div and subject:
            new_row = pd.DataFrame([{"Department": dept.upper().strip(), "Division": div.upper().strip(), "Subject": subject.upper().strip(), "Count": int(count)}])
            st.session_state.student_data = pd.concat([st.session_state.student_data, new_row], ignore_index=True)
            st.success(f"Added {count} students.")
            st.rerun()

st.sidebar.header("2. Available Rooms")
default_rooms = "101, 105, 200, 201, 204, 205, 209, 211, 213, 217, M303, M304, M306, M307, M309, M311, M312, M403, M404, M405, M406, M407, M409, M410, M411, M412, M413, M414, M415, M416, H110, H111, H205, H304, WR301, WR302, WR303, WR304, H310, M301"
rooms_input = st.sidebar.text_area("Enter Room Numbers (comma separated)", default_rooms)
room_list = [r.strip() for r in rooms_input.split(",") if r.strip()]

if st.sidebar.button("Clear All Data", type="primary"):
    st.session_state.student_data = pd.DataFrame(columns=["Department", "Division", "Subject", "Count"])
    st.rerun()

col1, col2 = st.columns([1, 2.5])

with col1:
    st.subheader("Current Student Pool")
    if not st.session_state.student_data.empty:
        st.session_state.student_data['Count'] = st.session_state.student_data['Count'].astype(int)
        st.dataframe(st.session_state.student_data, use_container_width=True, hide_index=True)
        total_students = st.session_state.student_data["Count"].sum()
        total_capacity = len(room_list) * 45
        st.info(f"Total Students: **{total_students}**\n\nTotal Capacity: **{total_capacity}**")

with col2:
    st.subheader("Generated Seating Matrix")
    if st.button("Generate Allocation", type="primary") and not st.session_state.student_data.empty:
        
        rooms_data = {r: {"Total": 0, "Unique_Groups": set(), "Allocations": {}} for r in room_list}
        chunks = []
        for _, row in st.session_state.student_data.iterrows():
            group_name = f"{row['Department']}_{row['Division']}_{row['Subject']}"
            display_name = f"{row['Department']} {row['Division']} ({row['Subject']})"
            remaining = int(row["Count"])
            while remaining > 0:
                take = min(15, remaining)
                chunks.append({"Group": group_name, "Display": display_name, "Count": take})
                remaining -= take
                
        chunks = sorted(chunks, key=lambda x: x["Count"], reverse=True)
        room_idx = 0
        unallocated_chunks = []
        
        # --- PHASE 1: STRICT ALLOCATION ---
        for chunk in chunks:
            placed = False
            start_idx = room_idx 
            while True:
                r_name = room_list[room_idx]
                r_data = rooms_data[r_name]
                future_total = r_data["Total"] + chunk["Count"]
                is_existing = chunk["Group"] in r_data["Unique_Groups"]
                future_unique = len(r_data["Unique_Groups"]) + (0 if is_existing else 1)
                
                if future_total <= 45 and future_unique <= 3:
                    r_data["Total"] += chunk["Count"]
                    r_data["Unique_Groups"].add(chunk["Group"])
                    key = chunk["Display"]
                    r_data["Allocations"][key] = r_data["Allocations"].get(key, 0) + chunk["Count"]
                    placed = True
                    room_idx = (room_idx + 1) % len(room_list)
                    break
                room_idx = (room_idx + 1) % len(room_list)
                if room_idx == start_idx: break
            if not placed: unallocated_chunks.append(chunk)

        # --- PHASE 2: HUMAN FALLBACK ---
        fallback_used = False
        if unallocated_chunks:
            fallback_used = True
            still_unallocated = []
            for chunk in unallocated_chunks:
                placed = False
                for r_name in room_list:
                    r_data = rooms_data[r_name]
                    if r_data["Total"] + chunk["Count"] <= 45:
                        r_data["Total"] += chunk["Count"]
                        r_data["Unique_Groups"].add(chunk["Group"])
                        key = chunk["Display"]
                        r_data["Allocations"][key] = r_data["Allocations"].get(key, 0) + chunk["Count"]
                        placed = True
                        break
                if not placed: still_unallocated.append(chunk)
            unallocated_chunks = still_unallocated

        # --- FORMATTING MATRIX ---
        final_rows = []
        for r_name, r_data in rooms_data.items():
            if r_data["Total"] > 0:
                row = {"Hall No": r_name}
                row.update(r_data["Allocations"])
                row["Room Total"] = r_data["Total"]
                final_rows.append(row)
            
        matrix_df = pd.DataFrame(final_rows)
        if not matrix_df.empty:
            cols = matrix_df.columns.tolist()
            cols.remove("Hall No"); cols.remove("Room Total")
            cols = ["Hall No"] + sorted(cols) + ["Room Total"]
            matrix_df = matrix_df[cols].fillna(0)
            
            # --- THE MAGIC BLANK SPACE FIX ---
            for col in matrix_df.columns:
                if col != "Hall No": 
                    matrix_df[col] = matrix_df[col].astype(int)
                    # Replace all zeros with an empty string
                    matrix_df[col] = matrix_df[col].replace(0, "")
            
            # Display cleanly without background highlights that conflict with empty strings
            st.dataframe(matrix_df, use_container_width=True)
            
            if unallocated_chunks: 
                st.error(f"Allocation incomplete. {sum(c['Count'] for c in unallocated_chunks)} students could not fit.")
            elif fallback_used:
                st.warning("⚠️ **Note:** To fit the final remainder students, the 'Max 3 Classes' rule was safely relaxed for a few rooms.")
            else: 
                st.success("✅ Allocation Complete! 100% strict adherence.")
            
            buffer = io.BytesIO()
            with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                matrix_df.to_excel(writer, index=False, sheet_name='Seating Matrix')
            
            st.download_button(
                label="📥 Download Real .xlsx File",
                data=buffer.getvalue(),
                file_name="Final_Exam_Seating_Matrix.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )