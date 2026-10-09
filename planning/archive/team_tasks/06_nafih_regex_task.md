# Nafih Task: Make The ID Format Configurable

## Goal

Right now `app/pages/1_Data_Compiler.py` only recognizes KTU-style roll numbers
(`B21CS001`, etc.) because the pattern is hardcoded. Your job: make it read the ID
pattern from the institution profile picked on the Setup page instead.

This is a small, single-file task. Do not touch any other file.

## Files You Can Edit

- `app/pages/1_Data_Compiler.py`

Do not edit `app/config.py` — the two profiles are already defined there for you to
use, not to change.

## Steps

1. Create your branch:

```bash
git checkout -b nafih-mvp-regex
```

2. Open `app/pages/1_Data_Compiler.py`.
3. Near the top, under the existing imports (`import streamlit as st`, `import pandas as pd`, `import re`), add:

```python
from config import get_active_profile
```

4. Find this line (inside the `if st.button(...)` block):

```python
        roll_pattern = re.compile(r'B\d{2}[A-Z]+\d+', re.IGNORECASE)
```

Replace it with:

```python
        profile_name, profile = get_active_profile()
        roll_pattern = re.compile(profile["id_pattern"], re.IGNORECASE)
```

5. Just above the `uploaded_files = st.file_uploader(...)` line, add a small line so
   the user can see which profile is active:

```python
profile_name, profile = get_active_profile()
st.caption(f"Using ID format for: **{profile_name}**")
```

(Yes, this calls `get_active_profile()` twice — once here for the caption, once
inside the button block. That's fine and intentional; don't try to remove the
"duplicate" call.)

6. Also fix the page title so it matches the new step numbering (Institution Setup
   is now Step 0, so this page is Step 1, not Step 0). Find:

```python
st.title("🗂️ Step 0: Raw Data Compiler")
```

Change it to:

```python
st.title("🗂️ Step 1: Data Compiler")
```

## Do Not Do

- Do not change the file-reading logic, the CSV/Excel handling, or the download button.
- Do not edit `app/config.py` or any other page.
- Do not add a new institution profile — that's a separate task if we need it later.

## Testing

```bash
cd app
pip install -r requirements.txt
streamlit run Home.py
```

1. Go to **Step 0: Institution Setup**, confirm it defaults to "TKM College (Engineering, current)".
2. Go to **Step 1: Data Compiler**. Confirm the caption shows "TKM College (Engineering, current)".
3. Upload a small test CSV with a few fake KTU-style IDs (e.g. `B21CS001`) mixed with
   junk text in other cells — confirm only the KTU-style ones get extracted.
4. Go back to Step 0, switch to "Sample School (Class 10)", return to Step 1 — confirm
   the caption now says "Sample School (Class 10)".
5. Upload a test file with a few 4-digit numbers (e.g. `1234`) — confirm those get
   extracted under the School profile, but would NOT have matched under the TKM profile.

## Send This Update To Leader

```text
Task completed by Nafih.
Files changed:
- app/pages/1_Data_Compiler.py

Manual test:
- TKM profile extraction: pass/fail
- School profile extraction: pass/fail
- Caption shows correct profile name: pass/fail

Notes:
- Mention anything confusing here.
```

## Push Your Work

```bash
git add app/pages/1_Data_Compiler.py
git commit -m "Make Data Compiler read ID pattern from institution profile"
git push -u origin nafih-mvp-regex
```

If you have push access, open a Pull Request into `main` and send the leader the link. If not, ask the leader to add you as a collaborator first, then push.
