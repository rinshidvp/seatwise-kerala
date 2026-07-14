import streamlit as st
from config import PROFILES, DEFAULT_PROFILE_NAME

st.set_page_config(page_title="Institution Setup", layout="centered")
st.title("Step 0: Institution Setup")
st.markdown(
    "Pick the institution profile for this session. Every later step (Data Compiler, "
    "Matrix Generator, Bench Allocator, Printable Maps) reads its rules — room capacity, "
    "max groups per room, bench layout, and ID format — from this choice instead of a "
    "hardcoded constant."
)

if "institution_profile_name" not in st.session_state:
    st.session_state.institution_profile_name = DEFAULT_PROFILE_NAME

profile_names = list(PROFILES.keys())
selected = st.selectbox(
    "Institution profile",
    options=profile_names,
    index=profile_names.index(st.session_state.institution_profile_name),
)
st.session_state.institution_profile_name = selected

profile = PROFILES[selected]
st.subheader("Active rules")
st.json(profile)

st.info("Now use the sidebar to go through Step 1 onward. They will use the rules shown above.")
