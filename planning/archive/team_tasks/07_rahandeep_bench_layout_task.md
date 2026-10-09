# Rahandeep Task: Make The Bench Layout Configurable

## Goal

Right now `app/pages/3_Bench_Allocator.py` and `app/pages/4_Printable_Maps.py` both
assume every room has exactly 15 benches (3 seats each = 45 seats), in a 3-column
layout. Your job: make both read the layout from the institution profile instead.

This is a two-file task, both about the same idea (bench count and column count),
so it's one coherent piece of work.

## Files You Can Edit

- `app/pages/3_Bench_Allocator.py`
- `app/pages/4_Printable_Maps.py`

Do not edit `app/config.py` or any other page.

## Steps

1. Create your branch:

```bash
git checkout -b rahandeep-mvp-bench-layout
```

### Part A — `app/pages/3_Bench_Allocator.py`

2. Under the existing imports, add:

```python
from config import get_active_profile
```

3. Find this line:

```python
st.title("🪑 Phase 2: Bench & Roll Number Allocator")
```

Change it to:

```python
st.title("🪑 Step 3: Bench & Roll Number Allocator")
```

4. Just after this line (start of the allocation engine section):

```python
            allocation_rows = []
            sl_no = 1
```

Add:

```python
            profile_name, profile = get_active_profile()
            total_benches = profile["columns"] * profile["benches_per_column"]
            capacity = profile["capacity"]
```

5. Find:

```python
                # 15 Benches, 3 seats each
                benches = [{'Left': '', 'Middle': '', 'Right': ''} for _ in range(15)]
                seat_path = [(i, pos) for pos in ['Left', 'Middle', 'Right'] for i in range(15)]
                seat_idx = 0
```

Replace with:

```python
                benches = [{'Left': '', 'Middle': '', 'Right': ''} for _ in range(total_benches)]
                seat_path = [(i, pos) for pos in ['Left', 'Middle', 'Right'] for i in range(total_benches)]
                seat_idx = 0
```

6. Find:

```python
                        if seat_idx < 45:
```

Replace with:

```python
                        if seat_idx < capacity:
```

### Part B — `app/pages/4_Printable_Maps.py`

7. Under the existing imports, add:

```python
from config import get_active_profile
```

8. Find:

```python
st.set_page_config(page_title="Phase 3: Printable Maps", layout="wide")
```

and the line right after it that starts `st.title(...)`. Change `"Phase 3: Printable Maps"` to `"Step 4: Printable Maps"`, and change the title text from `"Phase 3: Classroom Visual Maps"` to `"Step 4: Classroom Visual Maps"`.

9. Inside the `generate_visual_html(df)` function, right after the docstring / before
   `html = """`, add:

```python
    profile_name, profile = get_active_profile()
    columns = profile["columns"]
    benches_per_column = profile["benches_per_column"]
    total_benches = columns * benches_per_column
```

10. Find:

```python
        while len(benches) < 15:
            benches.append({'Class No': len(benches)+1, 'Left': '', 'Middle': '', 'Right': ''})
            
        # Draw 3 Columns (5 benches per column)
        for col_idx in range(3):
            html += f'<div class="column">'
            for b_idx in range(5):
                actual_idx = col_idx * 5 + b_idx
```

Replace with:

```python
        while len(benches) < total_benches:
            benches.append({'Class No': len(benches)+1, 'Left': '', 'Middle': '', 'Right': ''})
            
        # Draw columns based on the active institution profile
        for col_idx in range(columns):
            html += f'<div class="column">'
            for b_idx in range(benches_per_column):
                actual_idx = col_idx * benches_per_column + b_idx
```

## Optional Polish (Only If You Have Time)

The `.column { width: 32%; }` CSS rule in the `<style>` block assumes 3 columns.
With the School profile (2 columns), the page will still work correctly, it'll just
have extra whitespace instead of perfectly filling the row. If you want, you can make
the width dynamic (e.g. compute `width: {95/columns}%` and inject it into the style),
but this is a nice-to-have, not required — don't spend more than 15 minutes on it.

## Do Not Do

- Do not change the seat-assignment logic itself (which student goes in which seat).
- Do not change how files are uploaded or downloaded.
- Do not edit `app/config.py` or `app/pages/1_Data_Compiler.py` / `2_Matrix_Generator.py`.

## Testing

```bash
cd app
pip install -r requirements.txt
streamlit run Home.py
```

1. On Step 0, leave the default TKM profile. Manually build a small matrix (or use
   Step 2 with a couple of manual entries) and run it through Step 3 — confirm it
   still produces 15 benches per room, same as before.
2. Switch to the "Sample School (Class 10)" profile on Step 0. Re-run the same data
   through Step 3 — confirm it now produces 10 benches per room (2 columns × 5) and
   caps each room at 30 students instead of 45.
3. Take that output into Step 4 — confirm the printed map shows 2 columns of 5
   benches for the School profile, and 3 columns of 5 benches for the TKM profile.

## Send This Update To Leader

```text
Task completed by Rahandeep.
Files changed:
- app/pages/3_Bench_Allocator.py
- app/pages/4_Printable_Maps.py

Manual test:
- TKM profile: 15 benches, 45 cap: pass/fail
- School profile: 10 benches, 30 cap: pass/fail
- Printable map columns match profile: pass/fail

Notes:
- Mention anything confusing here.
```

## Push Your Work

```bash
git add app/pages/3_Bench_Allocator.py app/pages/4_Printable_Maps.py
git commit -m "Make bench/column layout read from institution profile"
git push -u origin rahandeep-mvp-bench-layout
```

If you have push access, open a Pull Request into `main` and send the leader the link. If not, ask the leader to add you as a collaborator first, then push.
