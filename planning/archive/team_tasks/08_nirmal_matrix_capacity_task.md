# Nirmal Task: Make Room Capacity And Max-Groups Configurable, Then Test Everything

## Goal

Right now `app/pages/2_Matrix_Generator.py` hardcodes every room to hold exactly 45
students and allow at most 3 different groups (branches/classes) per room. Your job:
make both numbers read from the institution profile. Then, since you're the one who
tests things, run the **whole pipeline** end-to-end for both institution profiles and
write down what you find.

## Files You Can Edit

- `app/pages/2_Matrix_Generator.py`
- `planning/team_tasks/09_mvp_testing_notes.md` (create it — a template is described below)

Do not edit `app/config.py` or any other page.

## Steps

1. Create your branch:

```bash
git checkout -b nirmal-mvp-matrix-capacity
```

2. Open `app/pages/2_Matrix_Generator.py`.
3. Under the existing imports, add:

```python
from config import get_active_profile
```

4. Find this line (right after `room_list = [...]` is built):

```python
if st.sidebar.button("Clear All Data", type="primary"):
```

Just **above** that line, add:

```python
profile_name, profile = get_active_profile()
capacity = profile["capacity"]
max_groups_per_room = profile["max_groups_per_room"]
st.sidebar.caption(f"Using rules for: **{profile_name}**")
```

5. Find:

```python
        total_capacity = len(room_list) * 45
```

Replace with:

```python
        total_capacity = len(room_list) * capacity
```

6. Find (inside "PHASE 1: STRICT ALLOCATION"):

```python
                if future_total <= 45 and future_unique <= 3:
```

Replace with:

```python
                if future_total <= capacity and future_unique <= max_groups_per_room:
```

7. Find (inside "PHASE 2: HUMAN FALLBACK"):

```python
                    if r_data["Total"] + chunk["Count"] <= 45:
```

Replace with:

```python
                    if r_data["Total"] + chunk["Count"] <= capacity:
```

## Do Not Do

- Do not touch this line — it's a separate, unrelated detail, out of scope:

```python
                take = min(15, remaining)
```

- Do not change the room list input, the manual-entry form, or the Excel export.
- Do not edit `app/config.py` or any other page.

## Testing (The Main Part Of Your Task)

```bash
cd app
pip install -r requirements.txt
streamlit run Home.py
```

Test the full pipeline twice — once per institution profile:

**Run 1 — TKM College profile (the default on Step 0):**
1. Step 2 (Matrix Generator): manually add 2-3 fake departments/divisions via "Manual Entry", generate the matrix. Confirm the capacity shown is rooms × 45 and no room gets more than 3 groups.
2. Step 3 (Bench Allocator): feed it a matching fake roll-number file, confirm 15 benches per room.
3. Step 4 (Printable Maps): confirm 3-column layout.

**Run 2 — switch to "Sample School (Class 10)" on Step 0, repeat the same 3 steps:**
1. Confirm Matrix Generator now caps at 30/room and only 1 group per room.
2. Confirm Bench Allocator now produces 10 benches per room.
3. Confirm Printable Maps shows a 2-column layout.

Write your results into `planning/team_tasks/09_mvp_testing_notes.md` using this template:

```md
# MVP Testing Notes

## Tested By

Nirmal

## Institution Profile Switch

- Step 0 profile picker works: yes/no

## TKM College Profile

- Matrix Generator capacity/max-groups correct: yes/no
- Bench Allocator: 15 benches per room: yes/no
- Printable Maps: 3 columns: yes/no

## Sample School Profile

- Matrix Generator capacity/max-groups correct: yes/no
- Bench Allocator: 10 benches per room: yes/no
- Printable Maps: 2 columns: yes/no

## Issues Found

- Write issues here, or write "No issues found."

## Notes For Leader

- Write anything the leader should check before the zeroth presentation demo.
```

## Send This Update To Leader

```text
Task completed by Nirmal.
Files changed:
- app/pages/2_Matrix_Generator.py
- planning/team_tasks/09_mvp_testing_notes.md

Full pipeline tested for both profiles: yes/no

Notes:
- Mention anything confusing or broken here.
```

## Push Your Work

```bash
git add app/pages/2_Matrix_Generator.py planning/team_tasks/09_mvp_testing_notes.md
git commit -m "Make Matrix Generator read capacity/max-groups from institution profile, add MVP test notes"
git push -u origin nirmal-mvp-matrix-capacity
```

If you have push access, open a Pull Request into `main` and send the leader the link. If not, ask the leader to add you as a collaborator first, then push.
