import streamlit as st
import pandas as pd
import io
from config import get_active_profile

st.set_page_config(page_title="Phase 2: Bench Allocator", layout="wide")
st.title("🪑 Step 3: Bench & Roll Number Allocator")
st.markdown("Upload the Matrix and your Master Roll Numbers file to generate the physical seating plan.")

col_m, col_r = st.columns(2)
with col_m:
    matrix_file = st.file_uploader("1. Upload Generated Matrix (.xlsx / .csv)", type=['csv', 'xlsx'])
with col_r:
    # Changed to accept a single Master file
    roll_file = st.file_uploader("2. Upload Master Roll Numbers (.xlsx / .csv)", type=['csv', 'xlsx'])
    
if st.button("Generate Physical Seating Plan", type="primary"):
    if matrix_file and roll_file:
        try:
            # 1. Load the Matrix
            df_matrix = pd.read_csv(matrix_file) if matrix_file.name.endswith('.csv') else pd.read_excel(matrix_file)
            
            # 2. Load the Master Roll Numbers 
            df_raw_rolls = pd.read_csv(roll_file) if roll_file.name.endswith('.csv') else pd.read_excel(roll_file)
            
            # Create a dictionary using the COLUMN HEADERS
            master_rolls = {}
            for col in df_raw_rolls.columns:
                # Drop empty cells and convert to a list of strings
                clean_rolls = [str(x).strip() for x in df_raw_rolls[col].dropna() if str(x).strip() != ""]
                master_rolls[col.strip()] = clean_rolls
                
            st.success("✅ Successfully linked Master Roll Numbers to Matrix Branches!")

            # 3. The Column-First Bench Allocation Engine
            allocation_rows = []
            sl_no = 1
            profile_name, profile = get_active_profile()
            total_benches = profile["columns"] * profile["benches_per_column"]
            capacity = profile["capacity"]
            
            for index, row in df_matrix.iterrows():
                hall = row['Hall No']
                
                hall_branches = {}
                for col in df_matrix.columns:
                    if col not in ['Hall No', 'Room Total']:
                        val = row[col]
                        if pd.notna(val) and str(val).strip() != "" and int(val) > 0:
                            hall_branches[col.strip()] = int(val)
                            
                sorted_branches = sorted(hall_branches.items(), key=lambda item: item[1], reverse=True)
                
                benches = [{'Left': '', 'Middle': '', 'Right': ''} for _ in range(total_benches)]
                seat_path = [(i, pos) for pos in ['Left', 'Middle', 'Right'] for i in range(total_benches)]
                seat_idx = 0
                
                for branch, count in sorted_branches:
                    for _ in range(count):
                        if seat_idx < capacity:
                            bench_idx, pos = seat_path[seat_idx]
                            
                            # NOW IT WILL FIND THE MATCH!
                            if branch in master_rolls and len(master_rolls[branch]) > 0:
                                roll_no = master_rolls[branch].pop(0)
                            else:
                                roll_no = f"[{branch}_N/A]"
                                
                            benches[bench_idx][pos] = roll_no
                            seat_idx += 1
                            
                # 4. Formatting output to match your 'rollnobench' format perfectly
                for i, bench in enumerate(benches):
                    hall_display = hall if i == 0 else '' 
                    if bench['Left'] or bench['Middle'] or bench['Right']:
                        allocation_rows.append({
                            'Blank1': '', 'Blank2': '', 'Hall No': hall_display,
                            'Sl.No': sl_no, 'Class No': i + 1,
                            'Left': bench['Left'], 'Middle': bench['Middle'], 'Right': bench['Right'],
                            'Blank3': ''
                        })
                        sl_no += 1
            
            final_df = pd.DataFrame(allocation_rows)
            
            st.dataframe(final_df, hide_index=True)
            
            # Export
            buffer = io.BytesIO()
            with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                final_df.to_excel(writer, index=False, sheet_name='Bench Allocation')
            st.download_button("📥 Download Final Bench Plan", data=buffer.getvalue(), file_name="Final_Bench_Plan.xlsx")
            
        except Exception as e:
            st.error(f"Error executing allocation: {e}")
    else:
        st.info("Please upload both the Matrix and the Master Roll Numbers file.")
