"""Every page boots through the real navigation, and the whole flow works on
the example school: load it, generate, print, mark absentees."""
import pytest
from streamlit.testing.v1 import AppTest

PAGES = [
    "pages/1_School_and_Rooms.py",
    "pages/2_Classes.py",
    "pages/3_Exam_Timetable.py",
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


def test_school_page_supports_json_and_excel_school_files():
    at = app()
    at.switch_page("pages/1_School_and_Rooms.py").run()
    assert not at.exception
    assert any(upload.label == "School file (.json or .xlsx)" for upload in at.get("file_uploader"))
    download_labels = {button.label for button in at.get("download_button")}
    assert "Download JSON school file" in download_labels
    assert "Download Excel school file" in download_labels


def load_example(at: AppTest) -> AppTest:
    at.switch_page("pages/1_School_and_Rooms.py").run()
    next(b for b in at.button if b.label == "Try an example school").click().run()
    assert not at.exception
    return at


def current_plan(at: AppTest):
    sid = at.session_state["exam"]["current"]
    return at.session_state["plans"][sid][0]


def test_example_school_flows_through_every_step():
    at = load_example(app())
    assert at.session_state["school"]["name"] == "GHSS Example, Kollam"
    assert len(at.session_state["exam"]["sessions"]) == 4

    at.switch_page("pages/3_Exam_Timetable.py").run()
    assert not at.exception
    assert any("Enough room" in s.value for s in at.success)
    overview = at.dataframe[0].value
    assert list(overview["Session"]) == ["Mon 12-10 · FN", "Mon 12-10 · AN", "Tue 13-10 · FN", "Tue 13-10 · AN"]
    assert "not enough" not in set(overview["Rooms needed"])

    at.switch_page("pages/4_Seating.py").run()
    next(b for b in at.button if b.label == "Generate seating").click().run()
    assert not at.exception
    plan = current_plan(at)
    assert plan.unseated == [] and plan.seated == 350
    checks = at.dataframe[0].value
    assert checks.iloc[0]["Result"] == "✅" and checks.iloc[1]["Result"] == "✅"
    # 10A roll 5 is marked for the separate room 116 - and is alone there
    separate = next(rp for rp in plan.rooms if rp.room.name == "116")
    assert [s.code for s in separate.students] == ["10A-5"]

    at.switch_page("pages/5_Print.py").run()
    assert not at.exception
    assert len(at.get("download_button")) == 8            # 7 documents (incl. duty chart) + Excel
    chart = next(d.value for d in at.dataframe if "Teacher" in d.value.columns)
    assert len([c for c in chart.columns if c not in ("Teacher", "Duties")]) == 4
    assert chart["Duties"].max() - chart["Duties"].min() <= 1

    at.switch_page("pages/6_After_the_Exam.py").run()
    assert not at.exception
    first_room = at.multiselect[0]
    first_room.select(first_room.options[0]).run()
    assert not at.exception
    sid = at.session_state["exam"]["current"]
    assert len(at.session_state["absentees"][sid]) == 1


def test_each_session_keeps_its_own_seating():
    at = load_example(app())
    at.switch_page("pages/4_Seating.py").run()
    next(b for b in at.button if b.label == "Generate seating").click().run()
    first = at.session_state["exam"]["current"]
    session_box = next(sb for sb in at.selectbox if sb.label == "Session")
    session_box.select_index(3).run()                      # Tue AN: Std 9 has no exam
    assert not at.exception
    assert any(b.label == "Generate seating" for b in at.button)
    next(b for b in at.button if b.label == "Generate seating").click().run()
    second = at.session_state["exam"]["current"]
    assert second != first and set(at.session_state["plans"]) == {first, second}
    assert current_plan(at).seated == 115 + 120            # Std 8 and Std 10 only
    assert at.session_state["plans"][first][0].seated == 350


def test_admission_clash_blocks_only_the_affected_session():
    at = load_example(app())
    at.switch_page("pages/4_Seating.py").run()
    next(b for b in at.button if b.label == "Generate seating").click().run()
    first = at.session_state["exam"]["current"]
    assert current_plan(at) is not None

    # Std 8 and Std 9 both write in the first session, but not in Tue AN.
    at.session_state["school"]["admission_ids"] = {"8B": ["7001"], "9A": ["7001"]}
    at.switch_page("pages/3_Exam_Timetable.py").run()
    assert not at.exception
    assert any("Admission number 7001" in err.value for err in at.error)
    assert "Resolve admission clash" in at.dataframe[0].value["Rooms needed"].tolist()

    at.switch_page("pages/4_Seating.py").run()
    assert not at.exception
    assert next(b for b in at.button if b.label == "Generate seating").disabled
    assert any("Admission number 7001" in err.value for err in at.error)
    assert not at.dataframe  # the previously generated room charts are not shown

    at.switch_page("pages/5_Print.py").run()
    assert not at.exception
    assert not at.get("download_button")

    at.switch_page("pages/4_Seating.py").run()
    next(sb for sb in at.selectbox if sb.label == "Session").select_index(3).run()
    assert not at.exception
    button = next(b for b in at.button if b.label == "Generate seating")
    assert not button.disabled
    button.click().run()
    assert not at.exception
    assert at.session_state["exam"]["current"] != first
    assert current_plan(at).seated > 0

    at.switch_page("pages/5_Print.py").run()
    assert not at.exception
    chart = next(d.value for d in at.dataframe if "Teacher" in d.value.columns)
    assert "Mon 12-10 · FN" not in chart.columns
    assert "Tue 13-10 · AN" in chart.columns


def test_adding_a_session_copies_papers():
    at = load_example(app())
    at.switch_page("pages/3_Exam_Timetable.py").run()
    at.date_input(key="new_session_date").set_value(__import__("datetime").date(2026, 10, 14)).run()
    at.selectbox(key="new_session_copy").select("Mon 12-10 · FN").run()
    next(b for b in at.button if b.label == "Add session").click().run()
    assert not at.exception
    sessions = at.session_state["exam"]["sessions"]
    assert len(sessions) == 5 and at.session_state["exam"]["current"] == "2026-10-14-FN"
    assert list(sessions[-1]["table"]["Paper"])[:3] == ["Malayalam"] * 3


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
