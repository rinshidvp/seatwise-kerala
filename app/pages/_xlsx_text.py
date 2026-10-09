"""Admission numbers from an uploaded class list - any CSV / Excel / text file.

Teachers' class lists are messy: a title, the year, a blank row, then Sl No,
Admission No and Name columns. Taking every number in the file would also take
the serial numbers, the year and digits in names, so for a table we pick the one
column that holds the IDs: the column with the most distinct ID-like cells
(3+ characters, at least one digit) that is not a 1, 2, 3 ... serial column.
Plain text (a pasted or .txt list) is read as a list of IDs.
"""
import io
import re

import pandas as pd

from pages._model import parse_id_list

_ID_CELL = re.compile(r"^[A-Z0-9/]*\d[A-Z0-9/]*$")


def _clean(value) -> str:
    text = str(value).strip().upper()
    if text.endswith(".0") and text[:-2].isdigit():      # whole numbers Excel stored as 56001.0
        text = text[:-2]
    return text


def _is_serial(cells: list[str]) -> bool:
    """A Sl No column: 1, 2, 3 ... (admission numbers can be consecutive too, but don't start at 1)."""
    numbers = [int(c) for c in cells if c.isdigit()]
    return len(numbers) >= 5 and numbers[0] <= 1 and numbers == list(range(numbers[0], numbers[0] + len(numbers)))


def ids_from_table(df: pd.DataFrame) -> list[str]:
    best: list[str] = []
    for col in df.columns:
        cells = [_clean(v) for v in df[col].dropna() if _clean(v) and _clean(v) != "NAN"]
        if _is_serial(cells):
            continue
        ids = list(dict.fromkeys(c for c in cells if len(c) >= 3 and _ID_CELL.match(c)))
        if len(ids) > len(best):
            best = ids
    return best


def _read_table(raw: bytes, name: str) -> pd.DataFrame | None:
    try:
        if name.endswith(".xlsx"):
            sheets = pd.read_excel(io.BytesIO(raw), header=None, dtype=str, sheet_name=None)
            return pd.concat(sheets.values(), ignore_index=True) if sheets else None
        if name.endswith(".csv"):
            return pd.read_csv(io.BytesIO(raw), header=None, dtype=str, sep=None, engine="python",
                               on_bad_lines="skip", encoding_errors="replace")
    except Exception:
        return None
    return None


def ids_from_file(uploaded) -> list[str]:
    """IDs from an uploaded file: the ID column of a spreadsheet, or every ID in a text file."""
    if uploaded is None:
        return []
    raw, name = uploaded.getvalue(), uploaded.name.lower()
    table = _read_table(raw, name)
    if table is not None and not table.empty:
        return ids_from_table(table)
    if name.endswith(".xlsx"):          # a broken spreadsheet - never read its binary as text
        return []
    for encoding in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            return parse_id_list(raw.decode(encoding))
        except UnicodeDecodeError:
            continue
    return []
