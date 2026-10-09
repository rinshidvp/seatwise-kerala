import streamlit as st

from pages._guide_content import STEPS
from pages._guide_render import GUIDE_CSS, SLIDES, slide_html, slide_index
from pages._state import load_example
from pages._theme import inject_theme


def go_to(index: int) -> None:
    st.session_state.guide_slide = index


inject_theme()
st.html(GUIDE_CSS)

# A step page's help link opens Guide?step=N in a new tab: start on that step's slide
if "guide_slide" not in st.session_state:
    st.session_state.guide_slide = slide_index(st.query_params.get("step"))
current = st.session_state.guide_slide
last = len(SLIDES) - 1

# Chapter buttons to jump anywhere (hidden on phones, where Back / Next is enough)
with st.container(horizontal=True, gap=None, key="g-chips"):
    for i, slide in enumerate(SLIDES):
        kind = "step" if slide["id"].startswith("step-") else "plain"
        state = "on" if i == current else "off"
        st.button(slide["chip"], key=f"g-chip-{kind}-{state}-{i}", on_click=go_to, args=(i,))

st.html(slide_html(current), unsafe_allow_javascript=True)

if SLIDES[current]["id"] == "ready":
    with st.container(key="guide-practice", horizontal=True, vertical_alignment="center"):
        st.html('<div class="g-practice-text"><b>First time?</b>Try it with an example school - '
                'rooms, classes and a language-day exam already filled in.</div>', width="stretch")
        if st.button("Try the example school", icon=":material/school:", key="guide-example"):
            load_example()
            st.switch_page(STEPS[3]["page"])

with st.container(key="g-navbar", horizontal=True, vertical_alignment="center"):
    st.button("Back", key="g-back", icon=":material/arrow_back:", on_click=go_to, args=(current - 1,),
              disabled=current == 0, shortcut="Left")
    st.html(f'<div class="g-count"><b>{current + 1}</b> / {len(SLIDES)}'
            f'<span>{SLIDES[current]["title"]}</span></div>', width="stretch")
    if current < last:
        st.button("Next", key="g-next", icon=":material/arrow_forward:", icon_position="right",
                  on_click=go_to, args=(current + 1,), shortcut="Right")
    else:
        with st.container(key="cta-start-guide", width="content"):
            st.page_link(STEPS[0]["page"], label="Start", icon=":material/arrow_forward:", icon_position="right")
