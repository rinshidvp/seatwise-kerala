"""Turning what a teacher types into rooms, classes and papers - and back into a school file."""
import pandas as pd
import pytest

from pages._engine import allocate, check_plan
from pages._model import compress_ids, parse_numbers, parse_other_papers, roll_ids
from pages._school import (
    build_papers,
    example_exam,
    example_school,
    exam_table_for,
    from_file,
    parse_classes,
    parse_rooms,
    to_file,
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
    back = from_file(to_file(school))
    assert back["name"] == school["name"] and back["per_bench"] == 2
    assert back["teachers"] == school["teachers"]
    assert back["admission_ids"] == {"10C": ["7001", "7002"]}
    assert back["rooms"].astype(str).equals(school["rooms"].astype(str))
    with pytest.raises(ValueError):
        from_file(b"{\"hello\": 1}")
    with pytest.raises(ValueError):
        from_file(b"not json")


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
