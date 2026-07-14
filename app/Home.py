import streamlit as st

st.set_page_config(
    page_title="Exam Seating Pro",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 SeatWise: Exam Seating System")
st.markdown("---")

st.markdown("""
### Welcome to the Automated Exam Seating System.

This software automates the entire examination seating process using strict mathematical constraints to guarantee zero errors — configurable per institution, not hardcoded to one college.

**👈 Please select a module from the sidebar to begin:**

* **Step 0: Institution Setup**
  Pick which institution's rules to use (room capacity, max groups per room, bench layout, ID format).

* **Step 1: Data Compiler**
  Upload the messy files you received and extract clean, correctly-formatted IDs.

* **Step 2: Matrix Generator**
  Upload your student counts and room availability to generate a mathematically perfect room matrix.

* **Step 3: Bench Allocator**
  Upload the generated Matrix and the compiled ID file. The system will generate the final physical seating plan (Left, Middle, Right) ensuring no two students from the same group sit together.

* **Step 4: Printable Maps**
  Turn the seating plan into printable classroom diagrams.
""")

st.info("System Status: All systems online. Ready for allocation.")