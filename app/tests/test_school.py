"""Turning what a teacher types into rooms, classes and papers - and back into a school file."""
from io import BytesIO

import pandas as pd
import pytest
from openpyxl import load_workbook

from pages._engine import allocate, check_plan
from pages._model import compress_ids, parse_numbers, parse_other_papers, roll_ids
from pages._school import (
    build_papers,
    example_exam,
    example_school,
    exam_table_for,
    example_timetable,
    from_excel_file,
    from_file,
    parse_classes,
    parse_rooms,
    to_file,
    to_excel_file,
)


def test_parse_numbers_accepts_the_ways_teachers_type_ranges():
    assert parse_numbers("3, 7, 15-18") == [3, 7, 15, 16, 17, 18]
    assert parse_numbers("15 - 18; 2") == [2, 15, 16, 17, 18]
    assert parse_numbers("20 to 22") == [20, 21, 22]
    assert parse_numbers("") == []
    with pytest.raises(ValueError, match="not a roll number"):
        parse_numbers("12, abc")


def test_roll_ids_skip_students_not_writing():
    assert roll_ids(6, "2, 4-5") == ["1", "3", "6"]


def test_other_papers_split_and_errors():
    ids = [str(i) for i in range(1, 41)]
    assert parse_other_papers("Hindi: 30-32; Arabic: 40", ids) == {"Hindi": ["30", "31", "32"], "Arabic": ["40"]}
    with pytest.raises(ValueError, match="not in this class"):
        parse_other_papers("Hindi: 41", ids)
    with pytest.raises(ValueError, match="both"):
        parse_other_papers("Hindi: 3; Arabic: 3", ids)
    with pytest.raises(ValueError, match="Subject: roll numbers"):
        parse_other_papers("3, 4", ids)


def test_compress_ids():
    assert compress_ids(["1", "2", "3", "5", "7", "8"]) == "1-3, 5, 7-8"
    assert compress_ids(["12034", "12035"]) == "12034-12035"


def test_rooms_and_classes_report_problems_in_plain_words():
    rooms, problems = parse_rooms(pd.DataFrame([
        {"Room": "101", "Bench columns": 2, "Benches per column": 6},
        {"Room": "101", "Bench columns": 2, "Benches per column": 6},
        {"Room": "102", "Bench columns": 0, "Benches per column": 6},
        {"Room": None, "Bench columns": None, "Benches per column": None},
    ]))
    assert [r.name for r in rooms] == ["101"]
    assert any("twice" in p for p in problems) and any("at least 1" in p for p in problems)
    classes, problems = parse_classes(pd.DataFrame([
        {"Class": "8", "Division": "A", "Strength": 40, "Not writing": "3"},
        {"Class": "8", "Division": "B", "Strength": 0, "Not writing": ""},
        {"Class": "9", "Division": "A", "Strength": 30, "Not writing": "x"},
    ]), {})
    assert [c.label for c in classes] == ["8A"] and len(classes[0].ids) == 39
    assert len(problems) == 2


def test_admission_numbers_replace_roll_numbers_for_that_class():
    classes, _ = parse_classes(pd.DataFrame([{"Class": "10", "Division": "A", "Strength": 3, "Not writing": ""}]),
                               {"10A": ["5501", "5502"]})
    assert classes[0].ids == ["5501", "5502"]


def test_same_standard_divisions_share_one_paper():
    school = example_school()
    classes, _ = parse_classes(school["classes"], {})
    papers, problems = build_papers(classes, example_exam())
    assert problems == []
    keys = {p.key: p.count for p in papers}
    assert keys["9 · Maths"] == 40 + 38 + 37        # 9B has roll 13 not writing
    assert keys["8 · Hindi"] == 7 and keys["8 · Arabic"] == 2
    assert keys["8 · Malayalam"] == 38 + 41 + 36 - 9


def test_missing_paper_is_reported():
    classes, _ = parse_classes(pd.DataFrame([{"Class": "8", "Division": "A", "Strength": 5, "Not writing": ""}]), {})
    exam = exam_table_for(classes)
    papers, problems = build_papers(classes, exam)
    assert papers == [] and "type the paper" in problems[0]


def test_exam_table_keeps_what_was_typed():
    classes, _ = parse_classes(example_school()["classes"], {})
    first = example_exam()
    again = exam_table_for(classes, first)
    assert again.equals(first)


def test_school_file_round_trip():
    school = example_school()
    school["admission_ids"] = {"10C": ["7001", "7002"]}
    back, exam = from_file(to_file(school))
    assert exam is None
    assert back["separate_room"] == "116"
    assert back["name"] == school["name"] and back["per_bench"] == 2
    assert back["teachers"] == school["teachers"]
    assert back["admission_ids"] == {"10C": ["7001", "7002"]}
    assert back["rooms"].astype(str).equals(school["rooms"].astype(str))
    with pytest.raises(ValueError):
        from_file(b"{\"hello\": 1}")
    with pytest.raises(ValueError):
        from_file(b"not json")


def test_excel_school_file_round_trip_includes_all_setup_and_timetable():
    school = example_school()
    school["admission_ids"] = {"10C": ["07001", "07002"]}
    timetable = example_timetable()
    timetable["mix"] = False

    back, exam = from_excel_file(to_excel_file(school, timetable))

    assert back["name"] == school["name"] and back["per_bench"] == 2
    assert back["teachers"] == school["teachers"]
    assert back["admission_ids"] == {"10C": ["07001", "07002"]}
    assert back["rooms"].astype(str).equals(school["rooms"].astype(str))
    assert back["classes"].astype(str).equals(school["classes"].astype(str))
    assert exam is not None
    assert exam["name"] == timetable["name"] and exam["mix"] is False
    assert [session["id"] for session in exam["sessions"]] == [
        session["id"] for session in timetable["sessions"]
    ]
    assert exam["sessions"][0]["table"].equals(timetable["sessions"][0]["table"])


@pytest.mark.parametrize("session_label", ["PM", None])
def test_excel_school_file_rejects_invalid_or_missing_session_labels(session_label):
    workbook = load_workbook(BytesIO(to_excel_file(example_school(), example_timetable())))
    workbook["Exam Sessions"]["B2"] = session_label
    output = BytesIO()
    workbook.save(output)

    with pytest.raises(ValueError, match="needs FN or AN.*row 2"):
        from_excel_file(output.getvalue())


def test_excel_school_file_accepts_trimmed_lowercase_session_labels():
    timetable = example_timetable()
    workbook = load_workbook(BytesIO(to_excel_file(example_school(), timetable)))
    for cell in workbook["Exam Sessions"]["B"][1:]:
        cell.value = f" {cell.value.lower()} "
    output = BytesIO()
    workbook.save(output)

    _, exam = from_excel_file(output.getvalue())
    assert [session["id"] for session in exam["sessions"]] == [
        session["id"] for session in timetable["sessions"]
    ]


def test_excel_school_file_rejects_non_workbooks():
    with pytest.raises(ValueError, match="valid SeatWise Excel"):
        from_excel_file(b"not an Excel workbook")


def test_example_school_seats_cleanly():
    school = example_school()
    rooms, _ = parse_rooms(school["rooms"])
    classes, _ = parse_classes(school["classes"], {})
    papers, _ = build_papers(classes, example_exam())
    plan = allocate(rooms, papers, per_bench=2, mix_front_back=True)
    assert plan.unseated == []
    students = [s for p in papers for s in p.students]
    rules = {r["Rule"]: r["Result"] for r in check_plan(plan, students)}
    assert rules["Every student has exactly one seat"] == "✅"
    assert rules["No two students of the same paper side by side"] == "✅"


class _Upload:
    def __init__(self, name, raw):
        self.name, self._raw = name, raw

    def getvalue(self):
        return self._raw


def test_class_list_picks_the_admission_column_not_serials_years_or_names():
    import io
    from pages._xlsx_text import ids_from_file
    rows = [["GOVT. HSS KOTTARAKKARA", "", ""], ["Class: +2 Commerce   Year: 2026-27", "", ""], ["", "", ""],
            ["Sl No", "Admission No", "Name"]]
    rows += [[i, 56000 + i, f"Student {i:02d}"] for i in range(1, 41)]
    buffer = io.BytesIO()
    pd.DataFrame(rows).to_excel(buffer, index=False, header=False)
    ids = ids_from_file(_Upload("list.xlsx", buffer.getvalue()))
    assert ids == [str(56000 + i) for i in range(1, 41)]
    csv = "\n".join(",".join(map(str, r)) for r in rows).encode()
    assert ids_from_file(_Upload("list.csv", csv)) == ids
    assert ids_from_file(_Upload("list.txt", b"56001\n56002, 56003")) == ["56001", "56002", "56003"]


def test_not_writing_also_works_for_admission_numbers():
    classes, _ = parse_classes(pd.DataFrame([{"Class": "+2", "Division": "Commerce", "Strength": 0,
                                              "Not writing": "56002"}]), {"+2 Commerce": ["56001", "56002", "56003"]})
    assert classes[0].ids == ["56001", "56003"]



def test_school_file_keeps_the_timetable():
    from pages._school import example_timetable, session_label
    timetable = example_timetable()
    school, exam = from_file(to_file(example_school(), timetable))
    assert exam["name"] == "Second Terminal Examination" and exam["mix"] is True
    assert [session_label(x) for x in exam["sessions"]] == [session_label(x) for x in timetable["sessions"]]
    first, again = timetable["sessions"][0]["table"], exam["sessions"][0]["table"]
    assert list(again["Paper"]) == list(first["Paper"])
    assert list(again["Writes today"]) == list(first["Writes today"])
    assert list(exam["sessions"][3]["table"]["Writes today"])[3:6] == [False] * 3     # Std 9 free on Tue AN


def test_an_older_school_file_still_loads():
    import json
    old = {"app": "SeatWise Kerala", "version": 1, "name": "Old School", "profile": "High School (Std 5-10)",
           "per_bench": 2, "rooms": [{"Room": "1", "Bench columns": 2, "Benches per column": 5}],
           "classes": [{"Class": "8", "Division": "A", "Strength": 30, "Not writing": ""}], "teachers": []}
    school, exam = from_file(json.dumps(old).encode())
    assert exam is None and school["separate_room"] == ""
    classes, problems = parse_classes(school["classes"], {})
    assert problems == [] and classes[0].separate == [] and len(classes[0].ids) == 30


def test_separate_room_column_marks_students():
    df = pd.DataFrame([{"Class": "8", "Division": "A", "Strength": 30, "Not writing": "13", "Separate room": "5, 13, 40"},
                       {"Class": "8", "Division": "B", "Strength": 10, "Not writing": "", "Separate room": "A12"}],
                      columns=["Class", "Division", "Strength", "Not writing", "Separate room"])
    classes, problems = parse_classes(df, {"8B": ["A11", "A12"]})
    assert classes[0].separate == ["5"] and classes[1].separate == ["A12"]
    assert any("13, 40 not in this class" in p for p in problems)
    papers, _ = build_papers(classes, pd.DataFrame([{"Class": "8A", "Writes today": True, "Paper": "English", "Other papers": ""},
                                                    {"Class": "8B", "Writes today": True, "Paper": "English", "Other papers": ""}]))
    marked = [x.code for x in papers[0].students if x.separate]
    assert marked == ["8A-5", "8B-A12"]


def test_session_helpers():
    import datetime as dt
    from pages._school import new_session, session_label, sort_sessions
    a = new_session(dt.date(2026, 10, 13), "FN")
    b = new_session(dt.date(2026, 10, 12), "AN")
    c = new_session(dt.date(2026, 10, 12), "FN")
    assert [x["id"] for x in sort_sessions([a, b, c])] == ["2026-10-12-FN", "2026-10-12-AN", "2026-10-13-FN"]
    assert session_label(b) == "Mon 12-10 · AN"
