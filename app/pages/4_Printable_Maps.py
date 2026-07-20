import streamlit as st
import pandas as pd
import streamlit.components.v1 as components
import base64
from config import get_active_profile

st.set_page_config(page_title="Step 4: Printable Maps", layout="wide")
st.title("🖨️ Step 4: Classroom Visual Maps")
st.markdown("Upload your **Final Bench Plan (Excel)** to generate beautiful, printable classroom diagrams for students and teachers.")

def generate_visual_html(df):
    """Converts the Bench DataFrame into a beautiful printable HTML map without the blackboard."""
    profile_name, profile = get_active_profile()
    columns = profile["columns"]
    benches_per_column = profile["benches_per_column"]
    total_benches = columns * benches_per_column

    html = """
    <html>
    <head>
    <style>
        body { font-family: 'Arial', sans-serif; background: #fff; color: #000; margin: 0; padding: 0; }
        /* This forces the printer to put exactly one room per A4 page */
        .page { page-break-after: always; padding: 40px; margin: 0 auto; width: 1000px; box-sizing: border-box; }
        .header { text-align: center; margin-bottom: 40px; } /* Increased bottom margin since board is gone */
        .header h1 { font-size: 3em; margin: 0; border-bottom: 4px solid #000; display: inline-block; padding-bottom: 5px; }
        .room-layout { display: flex; justify-content: space-between; gap: 30px; }
        .column { display: flex; flex-direction: column; gap: 20px; width: 32%; }
        .bench { border: 3px solid #000; padding: 10px; background-color: #fcfcfc; border-radius: 8px; }
        .bench-title { font-size: 1em; font-weight: bold; margin-bottom: 10px; text-align: center; color: #000; border-bottom: 2px solid #ccc; padding-bottom: 5px; }
        .seats { display: flex; justify-content: space-between; gap: 10px; }
        .seat { width: 32%; font-size: 0.9em; font-weight: bold; text-align: center; padding: 15px 2px; border: 2px dashed #666; background: #fff; word-wrap: break-word; min-height: 40px; display: flex; align-items: center; justify-content: center; }
        @media print { 
            body { -webkit-print-color-adjust: exact; } 
            .page { padding: 0; width: 100%; margin-top: 20px;}
        }
    </style>
    </head>
    <body>
    """
    
    # Fill down the Hall Numbers because the Excel sheet only puts the Hall No on the first row
    df_filled = df.copy()
    df_filled['Hall No'] = df_filled['Hall No'].replace('', pd.NA).ffill()
    
    # Group the data by room
    for hall, group in df_filled.groupby('Hall No', sort=False):
        # Ignore completely empty hall groupings if any sneaked in
        if pd.isna(hall) or str(hall).strip() == "": continue
            
        html += f'<div class="page">'
        html += f'<div class="header"><h1>ROOM: {hall}</h1></div>'
        html += f'<div class="room-layout">'
        
        benches = group.to_dict('records')
        # Fill any empty benches required by the active institution profile.
        while len(benches) < total_benches:
            benches.append({'Class No': len(benches)+1, 'Left': '', 'Middle': '', 'Right': ''})
            
        # Draw columns based on the active institution profile.
        for col_idx in range(columns):
            html += f'<div class="column">'
            for b_idx in range(benches_per_column):
                actual_idx = col_idx * benches_per_column + b_idx
                bench = benches[actual_idx]
                
                # Clean up NaN or blank values
                left = str(bench.get('Left', '')).replace('nan', '')
                middle = str(bench.get('Middle', '')).replace('nan', '')
                right = str(bench.get('Right', '')).replace('nan', '')
                
                html += f'''
                <div class="bench">
                    <div class="bench-title">BENCH {bench.get('Class No', actual_idx+1)}</div>
                    <div class="seats">
                        <div class="seat">{left}</div>
                        <div class="seat">{middle}</div>
                        <div class="seat">{right}</div>
                    </div>
                </div>
                '''
            html += f'</div>' # End column
        html += f'</div></div>' # End layout and page
        
    html += "</body></html>"
    return html

# --- UI ---
uploaded_file = st.file_uploader("Upload 'Final_Bench_Plan.xlsx' (From Phase 2)", type=['xlsx', 'csv'])

if uploaded_file:
    try:
        df = pd.read_excel(uploaded_file) if uploaded_file.name.endswith('.xlsx') else pd.read_csv(uploaded_file)
        
        st.success("File loaded! Generating classroom maps...")
        
        # Generate the HTML
        html_out = generate_visual_html(df)
        
        # Give them a download button
        b64 = base64.b64encode(html_out.encode('utf-8')).decode('utf-8')
        href = f'<a href="data:text/html;base64,{b64}" download="Printable_Classroom_Maps.html" target="_blank" style="display: inline-block; padding: 12px 24px; background-color: #4CAF50; color: white; text-align: center; text-decoration: none; font-size: 18px; font-weight: bold; border-radius: 8px; margin-bottom: 20px;">🖨️ Click Here to Download Printable File</a>'
        st.markdown(href, unsafe_allow_html=True)
        
        st.info("💡 **How to Print:** Click the green button above to download the file. Double-click the downloaded file to open it in your browser, then press **Ctrl + P**. It will automatically print exactly one room per page!")
        
        # Show a live preview on the screen
        st.markdown("### Live Preview (Scroll down to see all rooms)")
        st.components.v1.html(html_out, height=800, scrolling=True)
        
    except Exception as e:
        st.error(f"Error reading file. Make sure you uploaded the output from Phase 2. Details: {e}")
