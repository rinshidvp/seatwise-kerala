"""Invigilation duties for a whole exam: every session's rooms get a teacher.

How exam offices share duties, and what this follows:
- duties are spread evenly - whoever has had the fewest goes next;
- nobody does both sessions (FN and AN) of the same day if someone else can;
- nobody gets the same room twice in a row;
- the starting teacher moves on every session, so ties don't always fall on the same names.
Pure functions; deterministic for the same input.
"""
from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class SessionRooms:
    key: str              # session id
    label: str            # "12-10 FN"
    day: str              # "2026-10-12" - two sessions on the same day are FN and AN
    rooms: tuple          # room names used in this session, in order


def assign_duties(sessions: list[SessionRooms], teachers: list[str]) -> dict[str, dict[str, str]]:
    """session key -> {room: teacher}. Rooms get "" when there are more rooms than teachers."""
    teachers = [t for t in dict.fromkeys(t.strip() for t in teachers) if t]
    count = {t: 0 for t in teachers}
    last_room: dict[str, str] = {}
    days: dict[str, set] = {t: set() for t in teachers}
    result: dict[str, dict[str, str]] = {}
    for n, s in enumerate(sessions):
        free = list(teachers)
        result[s.key] = {}
        for room in s.rooms:
            if not free:
                result[s.key][room] = ""
                continue
            order = {t: (i - n) % len(teachers) for i, t in enumerate(teachers)}   # rotating start
            best = min(free, key=lambda t: (
                count[t],
                s.day in days[t],          # already on duty today
                last_room.get(t) == room,  # same room as last time
                order[t],
            ))
            free.remove(best)
            result[s.key][room] = best
            count[best] += 1
            days[best].add(s.day)
            last_room[best] = room
    return result


def duty_frame(sessions: list[SessionRooms], duties: dict[str, dict[str, str]], teachers: list[str]) -> pd.DataFrame:
    """Teacher x session chart (room numbers in the cells) with a total per teacher."""
    names = [t for t in dict.fromkeys(t.strip() for t in teachers) if t]
    rows = []
    for t in names:
        row = {"Teacher": t}
        for s in sessions:
            row[s.label] = next((room for room, who in duties.get(s.key, {}).items() if who == t), "")
        row["Duties"] = sum(1 for s in sessions if row[s.label])
        rows.append(row)
    return pd.DataFrame(rows, columns=["Teacher", *[s.label for s in sessions], "Duties"])
