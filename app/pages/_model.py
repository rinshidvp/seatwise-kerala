"""The school's data, as plain Python: rooms, classes, papers and students.

No Streamlit here, so everything can be tested directly. Pages turn their
tables into these objects with the parse_* helpers below; every parse error is
a short sentence a teacher can act on.
"""
import re
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Room:
    """A classroom used as an exam room: `columns` lines of benches side by
    side, each `rows` benches deep (front to back)."""
    name: str
    columns: int
    rows: int

    def seats(self, per_bench: int) -> int:
        return self.columns * self.rows * per_bench


@dataclass(frozen=True)
class Student:
    class_label: str   # "8A", "+2 Science B"
    sid: str           # roll number in the class, or admission number
    paper: str         # paper key, e.g. "8 · English"
    separate: bool = False   # seated in the separate room (CWSN / scribe)

    @property
    def code(self) -> str:
        """What is written on the desk and the charts: "8A-12"."""
        return f"{self.class_label}-{self.sid}"


@dataclass
class SchoolClass:
    standard: str      # "8", "10", "+1"
    division: str      # "A", "Science A"
    ids: list = field(default_factory=list)   # roll numbers (as text) or admission numbers
    separate: list = field(default_factory=list)   # ids seated in the separate room (CWSN / scribe)

    @property
    def label(self) -> str:
        joiner = "" if len(self.division) <= 2 and self.standard[-1:].isdigit() else " "
        return f"{self.standard}{joiner}{self.division}".strip()


@dataclass
class Paper:
    """One question paper in today's session: everyone writing it gets the same
    questions, so no two of them may sit side by side."""
    key: str           # "8 · English" - standard + subject, shared by all divisions of that standard
    students: list = field(default_factory=list)

    @property
    def count(self) -> int:
        return len(self.students)


# ---------- Parsing what teachers type ----------

def parse_numbers(text: str) -> list[int]:
    """"3, 7, 15-18" (or "15 - 18", "15 to 18") -> [3, 7, 15, 16, 17, 18].
    Raises ValueError with a readable message."""
    text = re.sub(r"\s*(?:-|–|\bto\b)\s*", "-", str(text or ""), flags=re.IGNORECASE)
    out = []
    for part in re.split(r"[,;\s]+", text):
        if not part:
            continue
        m = re.fullmatch(r"(\d+)-(\d+)", part)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            if a > b:
                a, b = b, a
            out.extend(range(a, b + 1))
        elif part.isdigit():
            out.append(int(part))
        else:
            raise ValueError(f"“{part}” is not a roll number or a range like 15-18")
    return sorted(set(out))


def roll_ids(strength: int, not_writing: str = "") -> list[str]:
    """Roll numbers 1..strength, minus the ones not writing (TC, long absent)."""
    skip = set(parse_numbers(not_writing))
    return [str(n) for n in range(1, int(strength) + 1) if n not in skip]


def parse_id_list(text: str) -> list[str]:
    """Admission numbers pasted or extracted from a file: any run of 2+ letters/digits
    containing a digit, in the order given, without duplicates."""
    seen, out = set(), []
    for token in re.findall(r"[A-Za-z0-9/]*\d[A-Za-z0-9/]*", str(text or "")):
        token = token.strip("/").upper()
        if len(token) >= 2 and token not in seen:
            seen.add(token)
            out.append(token)
    return out


def parse_other_papers(text: str, ids: list[str]) -> dict[str, list[str]]:
    """Second-language style splits: "Hindi: 3, 7, 15-18; Arabic: 20-24".

    Returns {subject: [ids]} for students who write another paper today. Ids
    may be roll ranges (numeric classes) or admission numbers. Raises
    ValueError for unknown ids or a student listed twice.
    """
    result: dict[str, list[str]] = {}
    text = str(text or "").strip()
    if not text:
        return result
    known = set(ids)
    taken: dict[str, str] = {}
    for chunk in re.split(r"[;\n]+", text):
        chunk = chunk.strip()
        if not chunk:
            continue
        if ":" not in chunk:
            raise ValueError(f"write it as “Subject: roll numbers”, e.g. “Hindi: 3, 7, 15-18” (got “{chunk}”)")
        subject, members = (s.strip() for s in chunk.split(":", 1))
        if not subject:
            raise ValueError(f"no subject name before “:{members}”")
        try:
            chosen = [str(n) for n in parse_numbers(members)]
        except ValueError:
            chosen = parse_id_list(members)
        for sid in chosen:
            if sid not in known:
                raise ValueError(f"{subject}: {sid} is not in this class")
            if sid in taken:
                raise ValueError(f"{sid} is listed for both {taken[sid]} and {subject}")
            taken[sid] = subject
        result.setdefault(subject, []).extend(chosen)
    return result


def compress_ids(ids: list[str]) -> str:
    """["1","2","3","5","7","8"] -> "1-3, 5, 7-8". Non-numeric ids are listed as they are."""
    nums = sorted(int(i) for i in ids if str(i).isdigit())
    others = [i for i in ids if not str(i).isdigit()]
    parts, start, prev = [], None, None
    for n in nums:
        if start is None:
            start = prev = n
        elif n == prev + 1:
            prev = n
        else:
            parts.append(f"{start}-{prev}" if prev > start else str(start))
            start = prev = n
    if start is not None:
        parts.append(f"{start}-{prev}" if prev > start else str(start))
    return ", ".join(parts + others)


def paper_key(standard: str, subject: str) -> str:
    return f"{str(standard).strip()} · {str(subject).strip()}"
