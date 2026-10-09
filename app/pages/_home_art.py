"""The Home page illustration: a Kerala classroom seen from above - two columns
of benches, two students per bench - filling seat by seat with three standards
(8th, 9th, 10th) so that no bench, and no bench behind another, holds two of
the same class. That is the app's promise, shown without words.

Pure SVG + CSS (no image file), shipped as an <img> data URI because st.html
strips inline <svg>; the animation CSS lives inside the SVG and still plays.
Motion is skipped for users who ask for reduced motion.
"""
from pages._theme import svg_img

STANDARD_COLORS = (("Std 8", "#FFE600"), ("Std 9", "#5AB0FF"), ("Std 10", "#FF7AC6"))
ROWS, BENCH_COLUMNS, SEATS = 6, 2, 2

_BENCH_W, _BENCH_H, _AISLE, _ROW_PITCH = 140, 34, 40, 46
_SEAT_W, _SEAT_H, _SEAT_GAP, _PAD = 60, 22, 8, 6
_X0, _Y0 = 44, 72
_FIRST_DELAY, _STEP_DELAY = 0.35, 0.1

# Inside the SVG document: an <img> can't see the page's CSS or web fonts.
_SVG_CSS = """
text { font-family: 'JetBrains Mono', Consolas, 'Courier New', monospace; font-weight: 700; }
.ha-seat { transform-box: fill-box; transform-origin: center; }
.ha-stamp { transform-box: fill-box; transform-origin: center; transform: rotate(-6deg); }
@media (prefers-reduced-motion: no-preference) {
    .ha-seat { animation: ha-pop .38s cubic-bezier(.3, 1.6, .5, 1) both; }
    .ha-stamp { animation: ha-stamp .45s cubic-bezier(.3, 1.4, .5, 1) 2.9s both; }
}
@keyframes ha-pop { from { opacity: 0; transform: scale(.15); } to { opacity: 1; transform: scale(1); } }
@keyframes ha-stamp {
    from { opacity: 0; transform: rotate(-6deg) scale(1.8); }
    to { opacity: 1; transform: rotate(-6deg) scale(1); }
}
"""

_CSS = """
<style>
.ha-wrap { max-width: 470px; margin: 0 auto; }
.ha { width: 100%; height: auto; display: block; }
.ha-legend {
    display: flex; flex-wrap: wrap; justify-content: center; gap: .4rem 1.1rem; margin-top: 1.3rem;
    font-family: var(--font-mono); font-size: .78rem; font-weight: 700; letter-spacing: .06em; text-transform: uppercase;
}
.ha-legend i { display: inline-block; width: 14px; height: 14px; border: 2.5px solid var(--ink); margin-right: .4rem; vertical-align: -2px; }
</style>
"""


def _seat_origin(row: int, column: int, seat: int) -> tuple[int, int]:
    bx = _X0 + column * (_BENCH_W + _AISLE)
    by = _Y0 + row * _ROW_PITCH
    return bx + _PAD + seat * (_SEAT_W + _SEAT_GAP), by + _PAD


def standard_of(row: int, column: int, seat: int) -> int:
    """0, 1 or 2 (Std 8, 9, 10). Neighbours on a bench and the bench in front always differ."""
    return (row + column + seat) % 3


def fill_order() -> list[tuple[int, int, int]]:
    """(row, bench column, seat) in the order seats fill: bench by bench, column by
    column, front to back - like the real engine."""
    return [(r, c, s) for c in range(BENCH_COLUMNS) for r in range(ROWS) for s in range(SEATS)]


def hall_illustration_html() -> str:
    benches, empty, filled = [], [], []
    for r in range(ROWS):
        for c in range(BENCH_COLUMNS):
            bx, by = _X0 + c * (_BENCH_W + _AISLE), _Y0 + r * _ROW_PITCH
            benches.append(f'<rect x="{bx}" y="{by}" width="{_BENCH_W}" height="{_BENCH_H}" '
                           f'fill="#F4F1EA" stroke="#000" stroke-width="3"/>')
            for s in range(SEATS):
                sx, sy = _seat_origin(r, c, s)
                empty.append(f'<rect x="{sx}" y="{sy}" width="{_SEAT_W}" height="{_SEAT_H}" '
                             f'fill="#fff" stroke="#000" stroke-width="1.5" stroke-dasharray="3 2"/>')
    for i, (r, c, s) in enumerate(fill_order()):
        sx, sy = _seat_origin(r, c, s)
        _label, color = STANDARD_COLORS[standard_of(r, c, s)]
        filled.append(f'<rect class="ha-seat" style="animation-delay:{_FIRST_DELAY + i * _STEP_DELAY:.3f}s" '
                      f'x="{sx}" y="{sy}" width="{_SEAT_W}" height="{_SEAT_H}" '
                      f'fill="{color}" stroke="#000" stroke-width="2"/>')
    seats = ROWS * BENCH_COLUMNS * SEATS
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 424">'
        f'<style>{_SVG_CSS}</style>'
        '<rect x="20" y="20" width="392" height="396" fill="#000"/>'
        '<rect x="8" y="8" width="392" height="396" fill="#fff" stroke="#000" stroke-width="4"/>'
        '<rect x="116" y="26" width="176" height="24" fill="#000"/>'
        '<text x="204" y="43" text-anchor="middle" font-size="12" fill="#FFE600" letter-spacing="3">BOARD</text>'
        + "".join(benches) + "".join(empty) + "".join(filled) +
        '<text x="26" y="388" font-size="13" fill="#000" letter-spacing="1">ROOM 8A</text>'
        '<g class="ha-stamp">'
        '<rect x="214" y="356" width="172" height="34" fill="#FFE600" stroke="#000" stroke-width="3"/>'
        f'<text x="300" y="378" text-anchor="middle" font-size="14" fill="#000">{seats} / {seats} SEATED ✓</text>'
        '</g></svg>'
    )
    picture = svg_img(svg, alt="A classroom from above: every bench seats two students of different standards", cls="ha")
    legend = "".join(f'<span><i style="background:{color}"></i>{label}</span>' for label, color in STANDARD_COLORS)
    return f'{_CSS}<div class="ha-wrap">{picture}<div class="ha-legend">{legend}</div></div>'
