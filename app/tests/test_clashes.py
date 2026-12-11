from pages._school import detect_admission_clashes
from pages._model import Paper, Student


def test_detects_admission_id_assigned_to_different_papers():
    papers = [
        Paper("8 · Mathematics", [
            Student("8A", "7001", "8 · Mathematics")
        ]),
        Paper("9 · Physics", [
            Student("9B", "7001", "9 · Physics")
        ]),
    ]

    admission_ids = {
        "8A": ["7001"],
        "9B": ["7001"],
    }

    result = detect_admission_clashes(papers, admission_ids)

    assert len(result) == 1
    assert "7001" in result[0]


def test_does_not_report_clash_for_one_paper():
    papers = [
        Paper("8 · Mathematics", [
            Student("8A", "7001", "8 · Mathematics")
        ])
    ]

    admission_ids = {
        "8A": ["7001"],
    }

    result = detect_admission_clashes(papers, admission_ids)

    assert result == []


def test_same_roll_number_in_different_classes_is_not_a_clash():
    papers = [
        Paper("8 · Mathematics", [
            Student("8A", "12", "8 · Mathematics")
        ]),
        Paper("9 · Physics", [
            Student("9A", "12", "9 · Physics")
        ]),
    ]

    admission_ids = {}

    result = detect_admission_clashes(papers, admission_ids)

    assert result == []