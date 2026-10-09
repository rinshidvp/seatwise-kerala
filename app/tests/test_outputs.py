"""Every printout must agree with the seating plan it came from."""
import io
import json
import re

import pandas as pd
import pytest

from pages._engine import allocate
from pages._model import Paper, Room, Student
from pages._outputs import (
    Heading,
    absentee_frame,
    absentee_html,
    class_rooms,
    notice_board_html,
    paper_count_frame,
    paper_count_html,
    room_charts_html,
    room_sheets_html,
    seat_finder_html,
    seating_frame,
    workbook_bytes,
)
from pages._school import build_papers, example_exam, example_school, parse_classes, parse_rooms

H = Heading(school="GHSS <Example>", exam="First Terminal", date_label="07-10-2026 · FN")


@pytest.fixture(scope="module")
def plan():
    school = example_school()
    rooms, _ = parse_rooms(school["rooms"])
    classes, _ = parse_classes(school["classes"], {})
    papers, _ = build_papers(classes, example_exam())
    return allocate(rooms, papers, per_bench=2, mix_front_back=True)


def everyone(plan):
    return [s for p in plan.papers.values() for s in p.students]


def test_paper_counts_add_up_per_room_and_overall(plan):
    df = paper_count_frame(plan)
    body, total = df[df.Room != "Total"], df[df.Room == "Total"].iloc[0]
    papers = [c for c in df.columns if c not in ("Room", "Total")]
    assert (body[papers].sum(axis=1) == body.Total).all()
    assert total.Total == len(everyone(plan)) == plan.seated
    for p in papers:
        assert total[p] == plan.papers[p].count


def test_notice_board_lists_every_student_once(plan):
    seen = []
    for label, rows in class_rooms(plan).items():
        for _room, ids, _paper in rows:
            seen += [f"{label}-{i}" for i in ids]
    assert sorted(seen) == sorted(s.code for s in everyone(plan))


def test_seating_frame_matches_plan(plan):
    df = seating_frame(plan)
    assert len(df) == plan.seated
    assert df.groupby(["Room", "Bench", "Seat"]).size().max() == 1          # one student per seat


def test_seat_finder_contains_every_student_and_no_raw_script_breaks(plan):
    page = seat_finder_html(plan, H)
    data = json.loads(re.search(r"<script type='application/json' id='seat-data'>(.*?)</script>", page, re.S).group(1))
    assert sorted(row[0] for row in data) == sorted(s.code for s in everyone(plan))
    where = plan.seat_of()
    for code, room, bench, seat, _paper in data[:20]:
        assert where[code][0] == room and where[code][2] == seat


def test_every_html_page_escapes_and_has_one_page_per_room(plan):
    charts = room_charts_html(plan, H)
    sheets = room_sheets_html(plan, H, {plan.rooms[0].room.name: "Anitha <K>"})
    for page in (charts, sheets, notice_board_html(plan, H), paper_count_html(plan, H)):
        assert "GHSS &lt;Example&gt;" in page and "<Example>" not in page
    assert charts.count("class='page'") == len(plan.rooms)
    assert sheets.count("class='page'") == len(plan.rooms)
    assert "Anitha &lt;K&gt;" in sheets


def test_room_sheet_paper_totals_match_room(plan):
    sheets = room_sheets_html(plan, H)
    for rp in plan.rooms:
        assert f"<td colspan='3'>Total</td><td class='num'>{len(rp.students)}</td>" in sheets


def test_workbook_has_all_sheets(plan):
    book = pd.read_excel(io.BytesIO(workbook_bytes(plan, {})), sheet_name=None)
    assert set(book) == {"Seating", "Notice board", "Question papers", "Invigilators"}
    assert len(book["Seating"]) == plan.seated


def test_absentee_statement_counts(plan):
    absent = {s.code for s in everyone(plan)[:5]}
    df = absentee_frame(plan, absent)
    assert df.Absent.sum() == 5 and df.Strength.sum() == plan.seated
    assert (df.Present + df.Absent == df.Strength).all()
    assert "ABSENTEE STATEMENT" in absentee_html(plan, H, absent)


def test_admission_numbers_and_single_desks_render():
    papers = [Paper("10 · English", [Student("10A", n, "10 · English") for n in ["12034", "12035", "12099"]]),
              Paper("9 · Maths", [Student("9B", str(i), "9 · Maths") for i in range(1, 4)])]
    plan = allocate([Room("Lab", 3, 2)], papers, per_bench=1)
    assert plan.unseated == []
    assert "Row 1" in room_charts_html(plan, H)
    assert "12034-12035, 12099" in notice_board_html(plan, H)


def test_notice_board_has_one_row_per_class_per_room(plan):
    # 8A writes Malayalam, Hindi and Arabic today; students only need their room once
    for label, rows in class_rooms(plan).items():
        rooms = [room for room, _ids, _papers in rows]
        assert len(rooms) == len(set(rooms)), (label, rooms)


def test_door_sheets_duty_chart_and_incident_log(plan):
    import io
    import pandas as pd
    from pages._duty import SessionRooms, assign_duties, duty_frame
    from pages._outputs import absentee_html, door_sheets_html, duty_chart_html, workbook_bytes
    h = Heading("GHSS Example", "Terminal", "12-10-2026 · FN")
    doors = door_sheets_html(plan, h)
    assert doors.count("class='page'") == len(plan.rooms)
    first = plan.rooms[0]
    assert f"ROOM {first.room.name}" in doors and f"<td class='num'>{len(first.students)}</td>" in doors

    sessions = [SessionRooms("a", "Mon 12-10 · FN", "2026-10-12", tuple(rp.room.name for rp in plan.rooms)),
                SessionRooms("b", "Mon 12-10 · AN", "2026-10-12", tuple(rp.room.name for rp in plan.rooms[:3]))]
    teachers = [f"T{i}" for i in range(1, 21)]
    chart = duty_frame(sessions, assign_duties(sessions, teachers), teachers)
    html = duty_chart_html(chart, h)
    assert "INVIGILATION DUTIES" in html and "Mon 12-10 · AN" in html and "12-10-2026" not in html

    incidents = [{"Room": first.room.name, "Student": first.students[0].code, "What happened": "chit <found>",
                  "Action taken": "reported"}]
    report = absentee_html(plan, h, set(), incidents)
    assert "MALPRACTICE LOG" in report and "chit &lt;found&gt;" in report
    assert "MALPRACTICE LOG" not in absentee_html(plan, h, set())

    book = pd.ExcelFile(io.BytesIO(workbook_bytes(plan, {}, chart)))
    assert "Duty chart (whole exam)" in book.sheet_names
