"""All the text in an uploaded CSV / Excel / text file, so numbers can be picked
out of messy class lists (titles, blank rows, names - anything goes)."""
import io

import pandas as pd


def file_text(uploaded) -> str:
    if uploaded is None:
        return ""
    raw = uploaded.getvalue()
    name = uploaded.name.lower()
    if name.endswith(".xlsx"):
        try:
            sheets = pd.read_excel(io.BytesIO(raw), header=None, dtype=str, sheet_name=None)
        except Exception:
            return ""
        return "\n".join(" ".join(str(v) for v in row if pd.notna(v))
                         for df in sheets.values() for row in df.itertuples(index=False))
    for encoding in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    return ""
