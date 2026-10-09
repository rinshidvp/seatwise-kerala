import streamlit as st

from pages._home_art import hall_illustration_html
from pages._state import load_example
from pages._theme import TOTAL_STEPS, inject_theme

st.set_page_config(page_title="SeatWise Kerala", page_icon="■", layout="wide")
inject_theme()

PAGES_META = [
    {"page": "pages/1_School_and_Rooms.py", "title": "School & Rooms", "hint": "Your classrooms, once"},
    {"page": "pages/2_Classes.py", "title": "Classes", "hint": "Divisions and strength"},
    {"page": "pages/3_Todays_Exam.py", "title": "Today's Exam", "hint": "Who writes which paper"},
    {"page": "pages/4_Seating.py", "title": "Seating", "hint": "Generate and check"},
    {"page": "pages/5_Print.py", "title": "Print", "hint": "Charts, notice board, papers"},
    {"page": "pages/6_After_the_Exam.py", "title": "After the Exam", "hint": "Absentee statement"},
]

# Explicitly declared navigation (st.Page/st.navigation) instead of Streamlit's
# implicit pages/*.py auto-discovery, which would also list the private _*.py
# helper modules. The built-in menu is hidden; render_sidebar() draws the steps.
module_pages = [st.Page(m["page"], title=m["title"]) for m in PAGES_META]
guide_page = st.Page("pages/Guide.py", title="How it works")


def step_number(index: int) -> str:
    return f"{index + 1:02}"


def render_home():
    """Two buttons and a picture: the steps live in the sidebar, the explaining in the guide."""
    words, picture = st.columns([1.3, 1], gap="large", vertical_alignment="center")
    with words:
        st.html(
            '<div class="tkm-home-kicker">SeatWise Kerala · School exams</div>'
            '<h1 class="tkm-home-title">Seat your whole school in <mark>minutes</mark>.</h1>'
            '<p class="tkm-home-sub">Classrooms, classes and today’s papers in. Room charts, '
            'notice board and question-paper counts out.</p>'
        )
        with st.container(horizontal=True, gap="medium", key="home-cta"):
            with st.container(key="cta-start-home", width="content"):
                st.page_link(module_pages[0], label="Start", icon=":material/arrow_forward:", icon_position="right")
            with st.container(key="cta-guide-home", width="content"):
                st.page_link(guide_page, label="How it works", icon=":material/help:")
        with st.container(key="home-example"):
            if st.button("or try it with an example school", type="tertiary", icon=":material/school:"):
                load_example()
                st.switch_page(module_pages[3])
    with picture:
        st.html(hall_illustration_html())


home_page = st.Page(render_home, title="Home", default=True)


def render_sidebar(current_index, on_guide):
    """Draw the brand bar, progress and step list. current_index is None on Home and the guide."""
    with st.sidebar:
        st.markdown(
            '<div class="tkm-brand"><div class="tkm-brand-name">SEATWISE KERALA</div>'
            '<div class="tkm-brand-sub">School exam seating</div></div>',
            unsafe_allow_html=True,
        )

        if current_index is None:
            label = "HOW IT WORKS" if on_guide else "OVERVIEW"
            squares = "□" * TOTAL_STEPS
        else:
            label = f"STEP {current_index + 1} OF {TOTAL_STEPS}"
            squares = "■" * (current_index + 1) + "□" * (TOTAL_STEPS - current_index - 1)
        st.markdown(
            f'<div class="tkm-progress"><span>{label}</span><span class="tkm-progress-bar">{squares}</span></div>',
            unsafe_allow_html=True,
        )

        home_state = "current" if current_index is None and not on_guide else "done"
        with st.container(key=f"nav-home-{home_state}"):
            st.page_link(home_page, label="⌂  Home")
        with st.container(key=f"nav-guide-{'current' if on_guide else 'done'}"):
            st.page_link(guide_page, label="?  How it works")

        with st.container(key="nav-steps"):
            for index, (meta, page) in enumerate(zip(PAGES_META, module_pages)):
                if current_index is None:
                    state = "idle"
                elif index > current_index:
                    state = "todo"
                elif index == current_index:
                    state = "current"
                else:
                    state = "done"
                with st.container(key=f"nav-step-{state}-{index}"):
                    tag = '<span class="tkm-here">YOU ARE HERE</span>' if state == "current" else ""
                    st.markdown(f'<span class="tkm-nav-num">{step_number(index)}</span>{tag}', unsafe_allow_html=True)
                    st.page_link(page, label=meta["title"])
                    st.markdown(f'<div class="tkm-nav-hint">{meta["hint"]}</div>', unsafe_allow_html=True)


def render_step_bar(current_index, on_guide):
    """Compact row of square step links, shown only on phones (see .st-key-stepbar CSS),
    where the sidebar would cover the page after every tap."""
    with st.container(key="stepbar"):
        home_state = "current" if current_index is None and not on_guide else "link"
        with st.container(key=f"stepbar-{home_state}-home"):
            st.page_link(home_page, label="⌂")
        with st.container(key=f"stepbar-{'current' if on_guide else 'link'}-guide"):
            st.page_link(guide_page, label="?")
        for index, page in enumerate(module_pages):
            state = "current" if index == current_index else "link"
            with st.container(key=f"stepbar-{state}-{index}"):
                st.page_link(page, label=step_number(index))


def render_next_step(current_index):
    """Footer link that moves the user on to the next step in the workflow."""
    st.markdown('<div class="tkm-next-rule"></div>', unsafe_allow_html=True)
    if current_index + 1 < len(PAGES_META):
        nxt = current_index + 1
        st.page_link(module_pages[nxt], label=f"Next step {step_number(nxt)}: {PAGES_META[nxt]['title']} →")
    else:
        st.page_link(home_page, label="All steps done · back to Home →")


nav = st.navigation([home_page, guide_page] + module_pages, position="hidden")
current = next((i for i, p in enumerate(module_pages) if p.url_path == nav.url_path), None)
on_guide = nav.url_path == guide_page.url_path

render_sidebar(current, on_guide)
render_step_bar(current, on_guide)
nav.run()
if current is not None:
    with st.container(key="next-step"):
        render_next_step(current)
