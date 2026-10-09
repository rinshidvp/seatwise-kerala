"""The guide must describe the app as it really is."""
from pathlib import Path

from pages._guide_content import STEPS, ui_labels
from pages._guide_render import SLIDES, slide_html, slide_index
from pages._home_art import BENCH_COLUMNS, ROWS, SEATS, fill_order, standard_of

ROOT = Path(__file__).resolve().parent.parent


def test_every_step_page_has_a_slide_in_order():
    step_pages = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "pages").glob("[0-9]_*.py"))
    assert [s["page"] for s in STEPS] == step_pages
    ids = [s["id"] for s in SLIDES]
    assert len(ids) == len(set(ids))
    for step in STEPS:
        assert ids[slide_index(str(step["number"]))] == f"step-{step['number']}"
    assert slide_index(None) == slide_index("99") == 0


def test_every_quoted_label_exists_on_its_page():
    for step in STEPS:
        # the page itself, plus the shared widgets every step page uses (e.g. the session chooser)
        source = (ROOT / step["page"]).read_text(encoding="utf-8") + (ROOT / "pages/_state.py").read_text(encoding="utf-8")
        labels = [label for text in step["actions"] + step["watch"] for label in ui_labels(text)]
        assert labels, f"Step {step['number']:02} quotes no on-screen labels"
        for label in labels:
            assert label in source, f"Step {step['number']:02}: no '{label}' on {step['page']}"


def test_every_slide_renders():
    for i, slide in enumerate(SLIDES):
        assert f'data-slide="{slide["id"]}"' in slide_html(i)


def test_home_picture_never_seats_one_standard_side_by_side_or_behind():
    order = fill_order()
    assert len(order) == len(set(order)) == ROWS * BENCH_COLUMNS * SEATS
    for r, c, s in order:
        if s + 1 < SEATS:
            assert standard_of(r, c, s) != standard_of(r, c, s + 1)
        if r + 1 < ROWS:
            assert standard_of(r, c, s) != standard_of(r + 1, c, s)


def test_rule_slide_gives_every_paper_its_own_colour():
    from pages._guide_render import _rule_colours
    colours = _rule_colours()
    assert len(set(colours.values())) == len(colours)
