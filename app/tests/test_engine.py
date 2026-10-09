"""The seating engine's promises, checked on fixed cases and on hundreds of
random schools: nobody writing the same paper sits side by side, everyone gets
exactly one seat when there's room, and no room is used beyond its benches."""
import random

import pytest

from pages._engine import allocate, check_plan, extra_rooms_needed, natural_key
from pages._model import Paper, Room, Student


def make_papers(spec: dict[str, int]) -> list[Paper]:
    """spec: {"8 · English": 40, ...} -> Papers with students 8English-1..40 etc."""
    papers = []
    for key, n in spec.items():
        label = key.replace(" · ", "").replace(" ", "")[:6]
        papers.append(Paper(key=key, students=[Student(label, str(i), key) for i in range(1, n + 1)]))
    return papers


def neighbours(plan):
    for rp in plan.rooms:
        for b in rp.benches:
            for x, y in zip(b.seats, b.seats[1:]):
                if x is not None and y is not None:
                    yield x, y


def all_students(papers):
    return [s for p in papers for s in p.students]


def test_two_per_bench_alternates_papers():
    papers = make_papers({"8 · English": 20, "9 · Maths": 20})
    plan = allocate([Room("R1", 2, 10)], papers, per_bench=2)
    assert plan.unseated == []
    assert all(x.paper != y.paper for x, y in neighbours(plan))
    assert all(None not in b.seats for b in plan.rooms[0].benches)   # 20 + 20 fill 20 benches exactly


def test_three_per_bench_bigger_group_takes_the_sides():
    papers = make_papers({"+1 · Physics": 40, "+2 · Chemistry": 20})
    plan = allocate([Room("H1", 2, 10)], papers, per_bench=3)
    assert plan.unseated == []
    for b in plan.rooms[0].benches:
        left, middle, right = b.seats
        assert left.paper == right.paper == "+1 · Physics"
        assert middle.paper == "+2 · Chemistry"


def test_one_paper_only_sits_spaced_out():
    papers = make_papers({"10 · Hindi": 9})
    plan = allocate([Room("R1", 1, 10)], papers, per_bench=3)
    benches = plan.rooms[0].benches
    assert [s is not None for s in benches[0].seats] == [True, False, True]
    assert plan.seated == 9
    assert all(x.paper != y.paper for x, y in neighbours(plan))


def test_rooms_are_used_in_order_and_unneeded_rooms_stay_out():
    papers = make_papers({"8 · English": 15, "9 · Maths": 15})   # 30 students; each room seats 20
    plan = allocate([Room("First", 2, 5), Room("Second", 2, 5), Room("Third", 2, 5)], papers, per_bench=2)
    assert [rp.room.name for rp in plan.rooms] == ["First", "Second"]


def test_not_enough_rooms_reports_unseated_and_how_many_more():
    papers = make_papers({"8 · English": 30, "9 · Maths": 30})
    rooms = [Room("Only", 2, 5)]                     # 10 benches = 20 seats for 60 students
    plan = allocate(rooms, papers, per_bench=2)
    assert len(plan.unseated) == 40
    assert extra_rooms_needed(rooms, papers, 2) == 2
    assert allocate(rooms + [Room("x", 2, 5)] * 2, papers, per_bench=2).unseated == []


def test_mix_front_back_two_per_bench():
    papers = make_papers({"8 · English": 30, "9 · Maths": 30})
    plan = allocate([Room("R", 3, 10)], papers, per_bench=2, mix_front_back=True)
    rows = check_plan(plan, all_students(papers))
    assert all(r["Result"] == "✅" for r in rows), rows


def test_single_desks_alternate_along_the_row():
    papers = make_papers({"S3 · Maths": 12, "S5 · Physics": 12})
    plan = allocate([Room("Lab", 6, 4)], papers, per_bench=1)
    assert plan.unseated == []
    assert all(x.paper != y.paper for x, y in neighbours(plan))


def test_language_day_classmates_in_different_papers_are_reported_not_failed():
    # 8A: most write Malayalam, some Hindi - same class, different papers
    # only 8A writes today, so its Malayalam and Hindi students must share benches
    mal = Paper("8 · Malayalam", [Student("8A", str(i), "8 · Malayalam") for i in range(1, 31)])
    hin = Paper("8 · Hindi", [Student("8A", str(i), "8 · Hindi") for i in range(31, 41)])
    plan = allocate([Room("R", 2, 15)], [mal, hin], per_bench=2)
    rows = {r["Rule"]: r["Result"] for r in check_plan(plan, mal.students + hin.students)}
    assert rows["No two students of the same paper side by side"] == "✅"
    assert rows["Wish: classmates not side by side"] == "⚠️"


def test_classmates_are_kept_apart_when_another_class_is_available():
    mal = Paper("8 · Malayalam", [Student("8A", str(i), "8 · Malayalam") for i in range(1, 21)])
    hin = Paper("8 · Hindi", [Student("8A", str(i), "8 · Hindi") for i in range(21, 31)])
    maths = Paper("9 · Maths", [Student("9A", str(i), "9 · Maths") for i in range(1, 31)])
    plan = allocate([Room("R", 2, 15)], [mal, hin, maths], per_bench=2)
    rows = {r["Rule"]: r["Result"] for r in check_plan(plan, mal.students + hin.students + maths.students)}
    assert rows["Wish: classmates not side by side"] == "✅"


def test_three_standards_share_two_seat_benches_without_wasting_seats():
    # the case that two fixed groups get wrong: 3 papers of similar size on 2-seat benches
    papers = make_papers({"8 · Malayalam": 115, "9 · Maths": 115, "10 · English": 120})
    plan = allocate([Room("Hall", 2, 200)], papers, per_bench=2)
    benches = sum(1 for b in plan.rooms[0].benches if any(b.seats))
    assert plan.unseated == [] and benches == 175          # 350 students, 2 per bench, no empty seat


def test_dominant_paper_sits_spaced_instead_of_side_by_side():
    papers = make_papers({"10 · English": 30, "9 · Maths": 10})
    plan = allocate([Room("Hall", 1, 100)], papers, per_bench=2)
    benches = sum(1 for b in plan.rooms[0].benches if any(b.seats))
    assert benches == 30                                   # every English student needs their own bench


def test_natural_order_of_standards():
    assert sorted(["10 · English", "8 · English", "9 · English"], key=natural_key) == \
        ["8 · English", "9 · English", "10 · English"]


@pytest.mark.parametrize("seed", range(300))
def test_random_schools_never_break_the_rules(seed):
    rng = random.Random(seed)
    per_bench = rng.choice([1, 2, 3])
    spec = {f"{rng.choice(['5', '8', '9', '10', '+1', '+2'])} · P{i}": rng.randint(1, 60)
            for i in range(rng.randint(1, 6))}
    papers = make_papers(spec)
    rooms = [Room(f"R{i}", rng.randint(1, 4), rng.randint(3, 10)) for i in range(rng.randint(1, 8))]
    mix = rng.random() < 0.5
    plan = allocate(rooms, papers, per_bench=per_bench, mix_front_back=mix)
    students = all_students(papers)

    # never two of the same paper side by side
    assert all(x.paper != y.paper for x, y in neighbours(plan))
    # nobody twice, nobody lost: seated + unseated = everyone
    seated = [s.code for rp in plan.rooms for s in rp.students]
    assert len(seated) == len(set(seated))
    assert sorted(seated + [s.code for s in plan.unseated]) == sorted(s.code for s in students)
    # no room holds more than its seats
    for rp in plan.rooms:
        assert len(rp.students) <= rp.room.seats(per_bench)
    # when it doesn't fit, the extra-room estimate makes it fit
    if plan.unseated:
        extra = extra_rooms_needed(rooms, papers, per_bench, mix)
        bigger = rooms + [rooms[-1]] * extra
        assert allocate(bigger, papers, per_bench=per_bench, mix_front_back=mix).unseated == []
    else:
        assert all(r["Result"] != "❌" for r in check_plan(plan, students))


@pytest.mark.parametrize("seed", range(200))
def test_random_schools_use_the_fewest_benches(seed):
    """In one big hall, benches used = the theoretical minimum:
    2 per bench: max(half the students, the biggest paper) - a paper can't share a bench with itself;
    3 per bench: max(a third of the students, half the biggest paper) - it can only take both side seats."""
    rng = random.Random(1000 + seed)
    per_bench = rng.choice([2, 3])
    spec = {f"{s} · P{i}": rng.randint(1, 80) for i, s in enumerate(rng.sample(["5", "8", "9", "10", "+1", "+2"], rng.randint(1, 5)))}
    papers = make_papers(spec)
    plan = allocate([Room("Hall", 1, 1000)], papers, per_bench=per_bench, mix_front_back=rng.random() < 0.5)
    used = sum(1 for b in plan.rooms[0].benches if any(b.seats))
    n, biggest = sum(spec.values()), max(spec.values())
    if per_bench == 2:
        assert used == max(-(-n // 2), biggest)
    else:
        assert used <= max(-(-n // 3), -(-biggest // 2)) + 1


def test_separate_room_seats_cwsn_students_one_per_bench_and_nobody_else():
    from pages._engine import allocate_school
    papers = make_papers({"8 · English": 40, "9 · Maths": 40})
    papers[0].students[4] = Student(papers[0].students[4].class_label, "5", "8 · English", True)
    papers[1].students[9] = Student(papers[1].students[9].class_label, "10", "9 · Maths", True)
    rooms = [Room("R1", 2, 10), Room("R2", 2, 10), Room("Office", 1, 4)]
    plan = allocate_school(rooms, papers, per_bench=2, separate_room="Office")
    office = next(rp for rp in plan.rooms if rp.room.name == "Office")
    assert sorted(s.sid for s in office.students) == ["10", "5"]
    assert all(b.seats[1] is None for b in office.benches)              # space for the scribe
    assert all(not s.separate for rp in plan.rooms if rp.room.name != "Office" for s in rp.students)
    assert plan.unseated == [] and plan.seated == 80


def test_separate_room_overflow_is_seated_normally():
    from pages._engine import allocate_school
    papers = [Paper("8 · English", [Student("8A", str(i), "8 · English", True) for i in range(1, 6)])]
    plan = allocate_school([Room("R1", 2, 5), Room("Office", 1, 2)], papers, per_bench=2, separate_room="Office")
    assert plan.seated == 5 and plan.unseated == []
