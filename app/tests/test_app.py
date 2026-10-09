"""Every page boots through the real navigation, and the whole flow works on
the example school: load it, generate, print, mark absentees."""
import pytest
from streamlit.testing.v1 import AppTest

PAGES = [
    "pages/1_School_and_Rooms.py",
    "pages/2_Classes.py",
    "pages/3_Todays_Exam.py",
    "pages/4_Seating.py",
    "pages/5_Print.py",
    "pages/6_After_the_Exam.py",
    "pages/Guide.py",
]


def app() -> AppTest:
    at = AppTest.from_file("Home.py", default_timeout=60)
    at.run()
    assert not at.exception
    return at


def test_home_starts_without_errors():
    app()


@pytest.mark.parametrize("page", PAGES)
def test_page_starts_without_errors_on_an_empty_school(page):
    at = app()
    at.switch_page(page).run()
    assert not at.exception


def load_example(at: AppTest) -> AppTest:
    at.switch_page("pages/1_School_and_Rooms.py").run()
    next(b for b in at.button if b.label == "Try an example school").click().run()
    assert not at.exception
    return at


def test_example_school_flows_through_every_step():
    at = load_example(app())
    assert at.session_state["school"]["name"] == "GHSS Example, Kollam"

    at.switch_page("pages/3_Todays_Exam.py").run()
    assert not at.exception
    assert any("Enough room" in s.value for s in at.success)

    at.switch_page("pages/4_Seating.py").run()
    next(b for b in at.button if b.label == "Generate seating").click().run()
    assert not at.exception
    plan = at.session_state["plan"]
    assert plan.unseated == [] and plan.seated == 350
    checks = at.dataframe[0].value
    assert checks.iloc[0]["Result"] == "✅" and checks.iloc[1]["Result"] == "✅"

    at.switch_page("pages/5_Print.py").run()
    assert not at.exception
    assert len([d for d in at.get("download_button")]) == 6

    at.switch_page("pages/6_After_the_Exam.py").run()
    assert not at.exception
    first_room = at.multiselect[0]
    first_room.select(first_room.options[0]).run()
    assert not at.exception
    assert len(at.session_state["absentees"]) == 1


def test_changing_classes_marks_the_seating_out_of_date():
    at = load_example(app())
    at.switch_page("pages/4_Seating.py").run()
    next(b for b in at.button if b.label == "Generate seating").click().run()
    school = at.session_state["school"]
    school["classes"].loc[0, "Strength"] = 30
    at.switch_page("pages/4_Seating.py").run()
    assert any("changed after this seating" in w.value for w in at.warning)


def test_guide_next_back_and_help_link():
    at = app()
    at.switch_page("pages/Guide.py").run()
    assert at.session_state["guide_slide"] == 0
    at.button(key="g-next").click().run()
    at.button(key="g-next").click().run()
    assert at.session_state["guide_slide"] == 2
    at.button(key="g-back").click().run()
    assert at.session_state["guide_slide"] == 1

    linked = AppTest.from_file("Home.py", default_timeout=60)
    linked.query_params["step"] = "4"
    linked.run()
    linked.switch_page("pages/Guide.py").run()
    from pages._guide_render import SLIDES
    assert SLIDES[linked.session_state["guide_slide"]]["id"] == "step-4"
