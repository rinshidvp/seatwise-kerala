"""Invigilation duties must be fair and sensible over a whole exam."""
import random

import pytest

from pages._duty import SessionRooms, assign_duties, duty_frame


def week(days=5, rooms=6):
    out = []
    for d in range(days):
        for half in ("FN", "AN"):
            out.append(SessionRooms(f"d{d}{half}", f"{12 + d}-10 {half}", f"2026-10-{12 + d}",
                                    tuple(f"R{i}" for i in range(1, rooms + 1))))
    return out


def test_every_room_gets_exactly_one_teacher_per_session():
    sessions = week()
    duties = assign_duties(sessions, [f"T{i}" for i in range(15)])
    for s in sessions:
        teachers = list(duties[s.key].values())
        assert set(duties[s.key]) == set(s.rooms)
        assert all(teachers) and len(teachers) == len(set(teachers))      # nobody in two rooms at once


def test_duties_are_spread_evenly():
    sessions = week()
    teachers = [f"T{i}" for i in range(15)]
    chart = duty_frame(sessions, assign_duties(sessions, teachers), teachers)
    assert chart.Duties.sum() == 60
    assert chart.Duties.max() - chart.Duties.min() <= 1


def test_nobody_does_fn_and_an_on_the_same_day_when_others_are_free():
    sessions = week(days=4, rooms=5)
    duties = assign_duties(sessions, [f"T{i}" for i in range(12)])     # 12 teachers >= 2 x 5 rooms
    for d in range(4):
        fn, an = set(duties[f"d{d}FN"].values()), set(duties[f"d{d}AN"].values())
        assert not fn & an


def test_same_room_is_not_given_twice_in_a_row_when_avoidable():
    sessions = week(days=3, rooms=4)
    duties = assign_duties(sessions, [f"T{i}" for i in range(8)])
    last = {}
    for s in sessions:
        for room, t in duties[s.key].items():
            assert last.get(t) != room
            last[t] = room


def test_more_rooms_than_teachers_leaves_rooms_to_fill_by_hand():
    s = [SessionRooms("a", "12-10 FN", "2026-10-12", ("R1", "R2", "R3"))]
    duties = assign_duties(s, ["Anitha", "Rajesh"])
    assert sorted(duties["a"].values()) == ["", "Anitha", "Rajesh"]


@pytest.mark.parametrize("seed", range(50))
def test_random_exams_stay_fair(seed):
    rng = random.Random(seed)
    teachers = [f"T{i}" for i in range(rng.randint(5, 30))]
    sessions = [SessionRooms(str(i), f"S{i}", f"day{i // 2}", tuple(f"R{j}" for j in range(rng.randint(1, len(teachers)))))
                for i in range(rng.randint(1, 12))]
    duties = assign_duties(sessions, teachers)
    chart = duty_frame(sessions, duties, teachers)
    assert chart.Duties.sum() == sum(len(s.rooms) for s in sessions)
    assert chart.Duties.max() - chart.Duties.min() <= 1
