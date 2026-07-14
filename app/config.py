"""Institution profiles for SeatWise.

Each profile holds every value that used to be hardcoded in the original
TKM-only tool (room capacity, max groups per room, bench layout, roll
number format). To support a new institution type, add a new entry here —
no other file should need a new hardcoded constant.
"""

import streamlit as st

PROFILES = {
    "TKM College (Engineering, current)": {
        "capacity": 45,
        "max_groups_per_room": 3,
        "columns": 3,
        "benches_per_column": 5,
        "id_pattern": r"B\d{2}[A-Z]+\d+",
        "grouping_label": "Branch/Division",
    },
    "Sample School (Class 10)": {
        "capacity": 30,
        "max_groups_per_room": 1,
        "columns": 2,
        "benches_per_column": 5,
        "id_pattern": r"\d{4}",
        "grouping_label": "Class/Section",
    },
}

DEFAULT_PROFILE_NAME = "TKM College (Engineering, current)"


def get_active_profile():
    """Returns (profile_name, profile_dict) for whatever was picked on the Institution Setup page."""
    name = st.session_state.get("institution_profile_name", DEFAULT_PROFILE_NAME)
    return name, PROFILES[name]
