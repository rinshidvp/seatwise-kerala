"""The seating engine.

How Kerala schools seat an exam: classrooms become exam rooms, every bench
takes 2 (high school) or 3 (higher secondary / college) students, and two
students writing the same question paper must never sit side by side.

The engine walks the benches of each room in order and fills each seat with
the paper that has the most students still waiting - among the papers that
differ from the student just to the left. Any two different papers may share
a bench (8th, 9th and 10th standard mix freely). A seat is left empty only when
every student still waiting writes the same paper as the neighbour, so the
last students of a big paper sit spaced out (A _ A) instead of side by side.

Softer wishes, used only when they cost no seats: a different paper from the
student in front (mix front and back), and no classmates side by side.

Single desks (1 per bench) are treated as rows: neighbours are the desks
left and right in the same row.
"""
import re
from dataclasses import dataclass, field, replace

from pages._model import Paper, Room, Student

SEAT_NAMES = {1: ["Desk"], 2: ["Left", "Right"], 3: ["Left", "Middle", "Right"]}


@dataclass
class Bench:
    number: int                 # 1.. inside the room: column by column, front to back
    column: int                 # 1..
    row: int                    # 1.. front to back
    seats: list = field(default_factory=list)   # Student or None, left to right

    def seat_name(self, index: int, per_bench: int) -> str:
        if per_bench == 1:
            return f"Desk {index + 1}"
        return SEAT_NAMES[per_bench][index]


@dataclass
class RoomPlan:
    room: Room
    benches: list = field(default_factory=list)

    @property
    def students(self) -> list:
        return [s for b in self.benches for s in b.seats if s is not None]

    def count_by_paper(self) -> dict[str, int]:
        out: dict[str, int] = {}
        for s in self.students:
            out[s.paper] = out.get(s.paper, 0) + 1
        return out


@dataclass
class SeatingPlan:
    rooms: list                 # RoomPlan, only rooms that got students
    unseated: list              # Student - nobody should be here; reported if seats run out
    per_bench: int
    mix_front_back: bool
    papers: dict                # key -> Paper

    def seat_of(self) -> dict:
        """Student code -> (room name, bench number, seat name)."""
        out = {}
        for rp in self.rooms:
            for b in rp.benches:
                for i, s in enumerate(b.seats):
                    if s is not None:
                        out[s.code] = (rp.room.name, b.number, b.seat_name(i, self.per_bench))
        return out

    @property
    def seated(self) -> int:
        return sum(len(rp.students) for rp in self.rooms)


def natural_key(text: str) -> list:
    """"8 · English" < "10 · English"; "+1 ..." < "+2 ..." - numbers compared as numbers."""
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", str(text))]


def _bench_layout(room: Room, per_bench: int) -> list[Bench]:
    """Benches of a room in filling order. Bench numbers run column by column,
    front to back - the way benches are counted on the charts."""
    if per_bench == 1:
        # single desks: a row of desks behaves like one long bench
        return [Bench(number=r + 1, column=1, row=r + 1, seats=[None] * room.columns) for r in range(room.rows)]
    benches, n = [], 0
    for c in range(room.columns):
        for r in range(room.rows):
            n += 1
            benches.append(Bench(number=n, column=c + 1, row=r + 1, seats=[None] * per_bench))
    return benches


def allocate(rooms: list[Room], papers: list[Paper], per_bench: int = 2,
             mix_front_back: bool = False) -> SeatingPlan:
    """Seat every student of `papers` in `rooms`, in the order the rooms are
    given (rooms that aren't needed stay empty). Each paper's students keep
    their order, so every room gets an unbroken run of roll numbers per class.

    mix_front_back: also try to give the student in front a different paper.
    """
    if per_bench not in SEAT_NAMES:
        raise ValueError("students per bench must be 1, 2 or 3")
    ordered = sorted(papers, key=lambda p: natural_key(p.key))
    queues = {p.key: list(p.students) for p in ordered}
    rank = {p.key: i for i, p in enumerate(ordered)}      # tie-break: natural paper order
    position = {k: 0 for k in queues}

    def remaining(k):
        return len(queues[k]) - position[k]

    def choose(left: Student | None, front: Student | None) -> str | None:
        open_papers = [k for k in queues if remaining(k)]
        allowed = [k for k in open_papers if left is None or k != left.paper]
        if not allowed:
            return None
        total = sum(remaining(k) for k in open_papers)
        biggest = max(open_papers, key=lambda k: (remaining(k), -rank[k]))
        # A paper with more than half of everyone left must be drained first,
        # or its last students end up sitting alone - soft wishes would cost seats.
        if remaining(biggest) * 2 > total and biggest in allowed:
            return biggest

        def wish(k):
            student = queues[k][position[k]]
            return (
                mix_front_back and front is not None and front.paper == k,
                left is not None and left.class_label == student.class_label,
                -remaining(k),
                rank[k],
            )
        return min(allowed, key=wish)

    plans = []
    for room in rooms:
        if not any(remaining(k) for k in queues):
            break
        rp = RoomPlan(room=room, benches=_bench_layout(room, per_bench))
        in_front: dict = {}                              # (column, seat) -> student on the bench in front
        for bench in rp.benches:
            for i in range(len(bench.seats)):
                left = bench.seats[i - 1] if i > 0 else None
                k = choose(left, in_front.get((bench.column, i)))
                if k is not None:
                    bench.seats[i] = queues[k][position[k]]
                    position[k] += 1
            for i, s in enumerate(bench.seats):
                in_front[(bench.column, i)] = s
            if not any(remaining(k) for k in queues):
                break
        if rp.students:
            plans.append(rp)
    unseated = [s for k in queues for s in queues[k][position[k]:]]
    return SeatingPlan(rooms=plans, unseated=unseated, per_bench=per_bench,
                       mix_front_back=mix_front_back, papers={p.key: p for p in papers})


def allocate_school(rooms: list[Room], papers: list[Paper], per_bench: int = 2,
                    mix_front_back: bool = False, separate_room: str = "") -> SeatingPlan:
    """allocate(), plus a separate room for students who need one (CWSN, a scribe,
    extra time): they sit one per bench on the first seat of `separate_room`,
    leaving space for a scribe; everyone else is seated in the other rooms. If
    there are more of them than benches, the rest are seated normally."""
    special = [s for p in sorted(papers, key=lambda p: natural_key(p.key)) for s in p.students if s.separate]
    target = next((r for r in rooms if r.name == separate_room), None)
    if not special or target is None:
        return allocate(rooms, papers, per_bench, mix_front_back)
    rp = RoomPlan(room=target, benches=_bench_layout(target, per_bench))
    placed = set()
    for bench, student in zip(rp.benches, special):
        bench.seats[0] = student
        placed.add(student.code)
    rest = [Paper(p.key, [s for s in p.students if s.code not in placed]) for p in papers]
    main = allocate([r for r in rooms if r.name != target.name], [p for p in rest if p.students],
                    per_bench, mix_front_back)
    return SeatingPlan(rooms=[rp] + main.rooms, unseated=main.unseated, per_bench=per_bench,
                       mix_front_back=mix_front_back, papers={p.key: p for p in papers})


def extra_rooms_needed(rooms: list[Room], papers: list[Paper], per_bench: int,
                       mix_front_back: bool = False, separate_room: str = "") -> int:
    """How many more rooms like the last one would seat everyone - a dry run of
    the real allocation, so the estimate can never disagree with the plan."""
    if not rooms:
        return 0
    extra = 0
    while allocate_school(rooms + [replace(rooms[-1], name=f"extra {i + 1}") for i in range(extra)],
                          papers, per_bench, mix_front_back, separate_room).unseated:
        extra += 1
        if extra > 500:
            break
    return extra


def check_plan(plan: SeatingPlan, expected: list[Student]) -> list[dict]:
    """The rule check shown under the seating: each rule, pass/fail, first problems."""
    seen: dict[str, int] = {}
    same_paper, same_class, front_back = [], [], []
    for rp in plan.rooms:
        by_pos = {}
        for b in rp.benches:
            for i, s in enumerate(b.seats):
                if s is None:
                    continue
                seen[s.code] = seen.get(s.code, 0) + 1
                by_pos[(b.column, b.row, i)] = s
            for x, y in zip(b.seats, b.seats[1:]):
                if x is not None and y is not None:
                    if x.paper == y.paper:
                        same_paper.append(f"{rp.room.name} bench {b.number}: {x.code} & {y.code}")
                    elif x.class_label == y.class_label:
                        same_class.append(f"{rp.room.name} bench {b.number}: {x.code} & {y.code}")
        if plan.mix_front_back:
            for (c, r, i), s in by_pos.items():
                behind = by_pos.get((c, r + 1, i))
                if behind is not None and behind.paper == s.paper:
                    front_back.append(f"{rp.room.name}: {s.code} & {behind.code}")
    missing = [s.code for s in expected if s.code not in seen]
    twice = [c for c, n in seen.items() if n > 1]

    def row(rule, problems, ok_text, hard=True):
        if not problems:
            return {"Rule": rule, "Result": "✅", "Details": ok_text}
        shown = "; ".join(problems[:4]) + (" …" if len(problems) > 4 else "")
        if hard:
            return {"Rule": rule, "Result": "❌", "Details": f"{len(problems)}: {shown}"}
        # Wishes, not rules: met wherever it costs no extra seats
        return {"Rule": rule, "Result": "⚠️", "Details": f"{len(problems)}, allowed - kept apart where seats allow: {shown}"}

    seat_problems = ([f"{len(missing)} not seated"] if missing else []) + ([f"{len(twice)} seated twice"] if twice else [])
    rows = [
        row("Every student has exactly one seat", seat_problems, f"{plan.seated} students seated"),
        row("No two students of the same paper side by side", same_paper, "none found"),
        row("Wish: classmates not side by side", same_class, "none - classmates never share a bench", hard=False),
    ]
    if plan.mix_front_back:
        rows.append(row("Wish: a different paper in front", front_back, "none found", hard=False))
    return rows
