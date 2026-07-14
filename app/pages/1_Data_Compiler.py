import streamlit as st
import pandas as pd
import re

st.set_page_config(page_title="Data Compiler", layout="wide")
st.title("🗂️ Step 0: Raw Data Compiler")
st.markdown("Upload all the messy Excel/CSV files you received from teachers. This tool will surgically extract the roll numbers and give you a single, perfectly formatted **Master File** to use in Phase 2.")

st.info("⚠️ **Important:** Before uploading, rename your teacher files to exactly match the Branch Name in your Matrix (e.g., rename to `CH A (CORE).csv`).")

# Allow multiple file uploads
uploaded_files = st.file_uploader("Drop all renamed Teacher Data Files here", type=['csv', 'xlsx'], accept_multiple_files=True)

if st.button("Compile Master File", type="primary"):
    if uploaded_files:
        roll_pattern = re.compile(r'B\d{2}[A-Z]+\d+', re.IGNORECASE)
        master_data = {}
        
        with st.spinner("Extracting roll numbers..."):
            for uploaded_file in uploaded_files:
                # The dictionary key becomes the filename
                branch_name = uploaded_file.name.replace(".csv", "").replace(".xlsx", "").strip()
                
                try:
                    # Read the file
                    if uploaded_file.name.endswith('.csv'):
                        df = pd.read_csv(uploaded_file, header=None, dtype=str)
                    else:
                        df = pd.read_excel(uploaded_file, header=None, dtype=str)
                        
                    clean_rolls = []
                    # Scan every cell for roll numbers
                    for col in df.columns:
                        for val in df[col].dropna():
                            val_str = str(val).strip().upper()
                            if roll_pattern.match(val_str) and val_str not in clean_rolls:
                                clean_rolls.append(val_str)
                                
                    clean_rolls.sort()
                    master_data[branch_name] = clean_rolls
                    st.write(f"✅ Extracted **{len(clean_rolls)}** roll numbers for `{branch_name}`")
                    
                except Exception as e:
                    st.error(f"❌ Error reading {uploaded_file.name}: {e}")
                    
        if master_data:
            # Pad lists so they are all the same length (required for CSVs)
            max_len = max([len(rolls) for rolls in master_data.values()] + [0])
            for branch in master_data:
                while len(master_data[branch]) < max_len:
                    master_data[branch].append("")
                    
            final_df = pd.DataFrame(master_data)
            
            st.success("🎉 Master file compiled successfully!")
            
            # Show a quick preview of the clean data
            st.markdown("### Data Preview")
            st.dataframe(final_df.head(10))
            
            # Provide the download button
            csv = final_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download 'Master_Rolls_Compiled.csv'",
                data=csv,
                file_name="Master_Rolls_Compiled.csv",
                mime="text/csv",
                use_container_width=True
            )
    else:
        st.warning("Please upload some files first.")