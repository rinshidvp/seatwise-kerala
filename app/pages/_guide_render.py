"""Turns the Guide's content (_guide_content.py) into slides for st.html.

The guide is a deck: one slide at a time, moved with Back / Next (Guide.py
keeps the slide number in session state). Slides are sized to fit a laptop
screen without scrolling; on phones the Back / Next bar sticks to the bottom.
st.html renders inline (no iframe) but strips inline <svg>, so icons are <img>
data URIs (_theme.svg_img). Visual vocabulary matches _theme.py: square
corners, thick black borders, hard shadows, yellow accent.
"""
import html
from functools import partial

from pages._guide_content import FAQ, MARKUP_RE, PRINT_CHECKLIST, READY, RULE, STEPS
from pages._theme import svg_img

ICONS = {
    "doc": '<path d="M6 2h9l5 5v15H6z"/><path d="M15 2v5h5M9 12h8M9 16h8"/>',
    "code": '<path d="M4 9h16M4 15h16M10 3 8 21M16 3l-2 18"/>',
    "door": '<path d="M6 21V3h11v18M3 21h18M14 12v.5"/>',
    "date": '<rect x="3" y="5" width="18" height="16"/><path d="M3 10h18M8 3v4M16 3v4"/>',
}
SEAT_COLOURS = ["#FFE600", "#9FD3FF", "#FFB3DA", "#A8F0C6", "#FFD09A", "#D6C4FF", "#FF9F9F", "#B8E6E6"]


def _icon(name: str, cls: str = "g-icon", color: str = "#000") -> str:
    return svg_img(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{color}" '
                   f'stroke-width="2.4" stroke-linecap="square">{ICONS[name]}</svg>', cls=cls)


def _e(text: str) -> str:
    return html.escape(text, quote=True)


def _head(kicker: str, title: str, lead: str = "") -> str:
    lead_html = f'<p class="g-lead">{_e(lead)}</p>' if lead else ""
    return f'<div class="g-kicker">{_e(kicker)}</div><h2 class="g-title">{_e(title)}</h2>{lead_html}'


def _plain_chip(title: str, note: str) -> str:
    return (f'<div class="g-chip g-plain">{_icon("doc", "g-chip-icon")}'
            f'<div><b>{_e(title)}</b><span>{_e(note)}</span></div></div>')


def _paper_of(seat: str) -> str:
    """A paper is standard + subject: "8A English" and "8B English" are the one Std 8 English paper."""
    words = seat.split()
    return f"{words[0].rstrip('ABCDEFGH') or words[0]} {words[-1]}"


def _rule_colours() -> dict[str, str]:
    """One colour per paper on the rule slide, never shared - same colour means same paper."""
    papers = dict.fromkeys(_paper_of(seat) for seats, _ in RULE["good"] + RULE["bad"] for seat in seats)
    return {paper: SEAT_COLOURS[i % len(SEAT_COLOURS)] for i, paper in enumerate(papers)}


# ---------- Slides ----------

def intro_slide() -> str:
    flow = "".join(
        f'<li><span class="g-flow-num">{s["number"]:02}</span>'
        f'<div><b>{_e(s["name"])}</b><span class="g-flow-text">{_e(s["headline"])}</span></div></li>'
        for s in STEPS)
    return ('<div class="g-kicker">How it works</div>'
            '<h1 class="g-title g-title-xl">From classrooms to <mark>printed charts</mark></h1>'
            '<p class="g-lead">Six steps. Set the school up once; after that, each exam takes minutes.</p>'
            f'<ol class="g-flow">{flow}</ol>'
            f'<p class="g-tip">Press <b>Next</b> (or the → key) to go through {len(SLIDES)} short slides.</p>')


def ready_slide() -> str:
    cards = "".join(
        f'<div class="g-card g-ready-card"><div class="g-icon-box">{_icon(item["icon"])}</div>'
        f'<div><b>{_e(item["title"])}</b><p>{_e(item["text"])}</p></div></div>'
        for item in READY)
    return (_head("Before you start", "Have these ready", "Collect these before you open Step 01.")
            + f'<div class="g-ready">{cards}</div>')


def _bench(seats: list[str], why: str, good: bool, colours: dict[str, str]) -> str:
    cells = "".join(f'<span style="background:{colours[_paper_of(p)]}">{_e(p)}</span>' for p in seats)
    mark = "✅" if good else "❌"
    return (f'<div class="g-bench {"g-ok" if good else "g-no"}"><div class="g-seats g-seats-{len(seats)}">{cells}</div>'
            f'<div class="g-why"><span class="g-mark">{mark}</span>{_e(why)}</div></div>')


def rule_slide() -> str:
    colours = _rule_colours()
    good = "".join(_bench(seats, why, True, colours) for seats, why in RULE["good"])
    bad = "".join(_bench(seats, why, False, colours) for seats, why in RULE["bad"])
    return (_head("The one rule", "No two neighbours write the same paper",
                  "A paper is one standard + one subject. Any two different papers may share a bench.")
            + f'<div class="g-rule-cols"><div class="g-benchlist"><div class="g-tag">Allowed</div>{good}</div>'
            + f'<div class="g-benchlist"><div class="g-tag g-tag-no">Not allowed</div>{bad}</div></div>'
            + f'<p class="g-note">{_e(RULE["note"])}</p>')


def _action_html(action: str) -> str:
    """[[Label]] becomes a button-like chip, {{Key}} a key cap; the rest is plain text."""
    out, pos = [], 0
    for match in MARKUP_RE.finditer(action):
        label, key = match.groups()
        out.append(_e(action[pos:match.start()]))
        out.append(f'<span class="g-ui">{_e(label)}</span>' if label else f'<span class="g-key">{_e(key)}</span>')
        pos = match.end()
    return "".join(out) + _e(action[pos:])


def step_slide(step: dict) -> str:
    n = step["number"]
    give = "".join(_plain_chip(title, note) for title, note in step["give"])
    get = "".join(_plain_chip(title, note) for title, note in step["get"])
    actions = "".join(f"<li><span>{_action_html(a)}</span></li>" for a in step["actions"])
    watch = "".join(f"<li>{_action_html(w)}</li>" for w in step["watch"])
    return (f'<div class="g-step-head"><div class="g-num">{n:02}</div><div>'
            f'<div class="g-kicker">Step {n:02} · {_e(step["name"])}</div>'
            f'<h2 class="g-title">{_e(step["headline"])}</h2></div></div>'
            f'<div class="g-io"><div class="g-io-col"><div class="g-tag">You give</div><div class="g-chips">{give}</div></div>'
            f'<div class="g-io-arrow" aria-hidden="true">→</div>'
            f'<div class="g-io-col"><div class="g-tag">You get</div><div class="g-chips g-get">{get}</div></div></div>'
            f'<div class="g-step-body"><div><div class="g-tag">On the screen</div><ol class="g-actions">{actions}</ol></div>'
            f'<div class="g-watch"><div class="g-tag">⚠ Watch out</div><ul>{watch}</ul></div></div>')


def print_slide() -> str:
    items = "".join(f'<label><input type="checkbox"><span>{_e(item)}</span></label>' for item in PRINT_CHECKLIST)
    return _head("Last check", "Before you print", "Tick each one.") + f'<div class="g-check">{items}</div>'


def stuck_slide() -> str:
    items = "".join(f'<details><summary>{_e(q)}</summary><p>{_e(a)}</p></details>' for q, a in FAQ)
    return _head("Help", "Stuck? Find what you see", "Tap a question to open it.") + f'<div class="g-faq">{items}</div>'


SLIDES = [
    {"id": "intro", "chip": "Start", "title": "How it works", "render": intro_slide},
    {"id": "ready", "chip": "Get ready", "title": "Have these ready", "render": ready_slide},
    {"id": "rule", "chip": "The rule", "title": "No two neighbours write the same paper", "render": rule_slide},
    *({"id": f"step-{s['number']}", "chip": f"{s['number']:02}", "title": f"Step {s['number']:02} · {s['name']}",
       "render": partial(step_slide, s)} for s in STEPS),
    {"id": "print", "chip": "Print", "title": "Before you print", "render": print_slide},
    {"id": "stuck", "chip": "Help", "title": "Stuck?", "render": stuck_slide},
]


def slide_index(step_param: str | None) -> int:
    """The slide a Guide?step=N link from a step page opens on; the first slide otherwise."""
    ids = [s["id"] for s in SLIDES]
    target = f"step-{step_param}"
    return ids.index(target) if target in ids else 0


# Each new slide starts at the top (on phones a slide can be taller than the screen)
_TO_TOP = ('<script>(function(){const m=document.querySelector(\'[data-testid="stMain"]\');'
           'if(m)m.scrollTo({top:0});})();</script>')


def slide_html(index: int) -> str:
    slide = SLIDES[index]
    return (f'<div class="g-slide g-slide-{slide["id"].split("-")[0]}" data-slide="{slide["id"]}">'
            f'{slide["render"]()}</div>{_TO_TOP}')


EXTRA_CSS = """
.g-flow { grid-template-columns: repeat(6, 1fr); gap: 1.2rem; }
.g-flow li + li::before { left: -1.15rem; }
.g-chips.g-get .g-chip { --c: var(--accent); }
.stApp .st-key-guide-practice [data-testid="stButton"] button { background: var(--accent) !important; box-shadow: 4px 4px 0 var(--surface) !important; }
.stApp .st-key-guide-practice [data-testid="stButton"] button:hover { background: var(--surface) !important; }
.g-rule-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 1.8rem; max-width: 60rem; }
.g-slide-rule .g-title, .g-slide-rule .g-lead { max-width: none; }
.g-note { margin: .9rem 0 0; font-weight: 700; }
.g-mark { font-size: 1.1rem; text-align: center; }
.g-slide-rule .g-note { margin-top: .8rem; }
.g-benchlist { display: grid; gap: .7rem; align-content: start; }
.g-benchlist .g-tag { margin: 0; }
.g-benchlist .g-tag-no { color: #C1121F; }
.g-bench { display: grid; grid-template-columns: 1fr; gap: .3rem; }
.g-bench .g-seats { max-width: 22rem; }
.g-seats { display: flex; border: var(--border); background: var(--paper); padding: .3rem; gap: .3rem; box-shadow: 3px 3px 0 var(--ink); }
.g-seats span { flex: 1 1 0; min-width: 0; text-align: center; border: 2px solid var(--ink); padding: .35rem .2rem;
    font-family: var(--font-mono); font-weight: 700; font-size: .74rem; line-height: 1.15; }
.g-no .g-seats { box-shadow: 3px 3px 0 #FF3B30; border-color: #C1121F; }
.g-why { font-size: .92rem; line-height: 1.35; display: flex; gap: .5rem; align-items: baseline; }
.g-why .g-mark { flex: 0 0 auto; }
@media (max-width: 1150px) { .g-flow { grid-template-columns: repeat(3, 1fr); } }
@media (min-width: 641px) and (max-height: 760px) {
    .g-benchlist { gap: .45rem; }
    .g-bench { gap: .15rem; }
    .g-seats span { padding: .22rem .2rem; }
    .g-slide-rule .g-note { margin-top: .5rem; font-size: .92rem; }
}
@media (max-width: 640px) {
    .g-flow { grid-template-columns: 1fr; gap: .4rem; }
    .g-flow li { padding: .35rem .55rem; }
    .g-tip { margin-top: .7rem; }
    .g-ready { gap: .45rem; }
    .g-ready-card { padding: .5rem .65rem; }
    .g-ready-card p { font-size: .8rem; }
    .g-practice-text { font-size: .8rem; }
    .g-rule-cols { grid-template-columns: 1fr; gap: .6rem; }
    .g-bench { grid-template-columns: 1fr; gap: .25rem; }
    .g-seats span { font-size: .7rem; padding: .25rem .15rem; }
    .g-why { font-size: .82rem; }
    .g-benchlist { gap: .45rem; }
    .g-slide-rule .g-note { display: none; }
}
/* Short phones (e.g. 360 x 740): a little tighter again, so Back / Next stays on screen */
@media (max-width: 640px) and (max-height: 780px) {
    [data-testid="stMainBlockContainer"]:has(.g-slide) { padding-top: 3.1rem !important; }
    [data-testid="stMainBlockContainer"]:has(.g-slide) > [data-testid="stVerticalBlock"] { gap: .5rem; }
    .g-kicker { margin-bottom: .2rem; }
    .g-title-xl { font-size: 1.55rem !important; }
    .g-lead { font-size: .86rem; margin-bottom: .4rem; line-height: 1.35; }
    .g-flow { gap: .3rem; margin-top: .5rem !important; }
    .g-flow li { padding: .28rem .55rem; }
    .g-flow-num { width: 1.6rem; height: 1.6rem; font-size: .82rem; }
    .g-flow-text { font-size: .8rem; }
    .g-tip { margin-top: .5rem; font-size: .88rem; }
    .g-ready { gap: .35rem; }
    .g-ready-card { padding: .38rem .6rem; }
    .g-ready-card p { font-size: .78rem; }
    .g-icon-box { width: 2rem; height: 2rem; }
    .g-icon-box .g-icon { width: 1.2rem; height: 1.2rem; }
    .g-step-head { margin-bottom: .35rem; }
    .g-num { width: 2.3rem; height: 2.3rem; font-size: 1.05rem; }
    .g-io { gap: .35rem; }
    .g-chip { padding: .25rem .45rem; }
    .g-step-body { margin-top: .4rem; gap: .5rem; }
    .g-actions li { font-size: .84rem; line-height: 1.45; padding: .18rem 0; }
    .g-watch { padding: .45rem .65rem; }
    .g-watch li { font-size: .8rem; margin: .1rem 0; }
    .g-rule-cols { gap: .35rem; }
    .g-benchlist { gap: .25rem; }
    .g-seats span { padding: .16rem .12rem; }
    .g-why { font-size: .78rem; }
    .g-faq summary { padding: .3rem .6rem; font-size: .82rem; }
    .g-check label { padding: .35rem .65rem; font-size: .86rem; }
}
"""


GUIDE_CSS = r"""
<style>
/* ---------- Deck frame: chapter bar, one slide, Back / Next bar ---------- */
:root { --g-chrome: 15.8rem; --g-practice: 5rem; }
[data-testid="stMainBlockContainer"]:has(.g-slide) { padding-top: 4.6rem !important; padding-bottom: .6rem !important; }
[data-testid="stMainBlockContainer"]:has(.g-slide) > [data-testid="stVerticalBlock"] { gap: .8rem; }
.g-slide { min-height: calc(100dvh - var(--g-chrome)); }
/* The practice-files bar sits under the "Get ready" slide, so that slide is shorter by its height */
.g-slide-ready { min-height: calc(100dvh - var(--g-chrome) - var(--g-practice)); }
@media (prefers-reduced-motion: no-preference) {
    .g-slide { animation: g-in .26s ease-out both; }
}
@keyframes g-in { from { opacity: 0; transform: translateX(24px); } to { opacity: 1; transform: none; } }

/* Chapter bar (laptop) */
.st-key-g-chips { gap: 0 !important; border: var(--border); background: var(--surface); box-shadow: var(--shadow); flex-wrap: nowrap !important; }
.st-key-g-chips > [data-testid="stElementContainer"] { flex: 1 1 auto; width: auto !important; margin: 0 !important; }
.st-key-g-chips > [data-testid="stElementContainer"] + [data-testid="stElementContainer"] { border-left: var(--border-thin); }
.stApp .st-key-g-chips [data-testid="stButton"] button {
    width: 100%; min-height: 2.3rem; padding: .2rem .45rem; border: none !important; box-shadow: none !important;
    background: var(--surface) !important; transform: none !important;
}
.stApp .st-key-g-chips [data-testid="stButton"] button p {
    font-family: var(--font-mono) !important; font-size: .72rem !important; letter-spacing: .04em; white-space: nowrap;
}
.stApp [class*="st-key-g-chip-step"] [data-testid="stButton"] button { background: var(--ink) !important; }
.stApp [class*="st-key-g-chip-step"] [data-testid="stButton"] button p { color: var(--accent) !important; }
.stApp [class*="st-key-g-chip-"] [data-testid="stButton"] button:hover { background: var(--paper) !important; }
.stApp [class*="st-key-g-chip-step"] [data-testid="stButton"] button:hover { background: #333 !important; }
.stApp [class*="st-key-g-chip-"][class*="-on-"] [data-testid="stButton"] button {
    background: var(--accent) !important; box-shadow: inset 0 -5px 0 var(--ink) !important;
}
.stApp [class*="st-key-g-chip-"][class*="-on-"] [data-testid="stButton"] button p { color: var(--ink) !important; }

/* Back / Next bar: always at the bottom of the screen */
div:has(> .st-key-g-navbar) { position: sticky; bottom: .4rem; z-index: 30; }
.st-key-g-navbar { background: var(--surface); border: var(--border); box-shadow: var(--shadow); padding: .4rem .6rem; gap: .8rem !important; }
.g-count { text-align: center; font-family: var(--font-mono); font-weight: 700; font-size: .9rem; line-height: 1.2; }
.g-count b { font-size: 1.15rem; }
.g-count span { display: block; font-size: .7rem; letter-spacing: .06em; text-transform: uppercase; color: #555; font-weight: 400; }
.stApp .st-key-g-back [data-testid="stButton"] button,
.stApp .st-key-g-next [data-testid="stButton"] button { min-height: 2.75rem; padding: .35rem 1.3rem; }
.stApp .st-key-g-next [data-testid="stButton"] button { background: var(--ink) !important; box-shadow: 3px 3px 0 var(--accent) !important; }
.stApp .st-key-g-next [data-testid="stButton"] button p,
.stApp .st-key-g-next [data-testid="stButton"] button [data-testid="stIconMaterial"] { color: var(--accent) !important; font-size: 1.02rem !important; }
.stApp .st-key-g-next [data-testid="stButton"] button:hover { background: var(--accent) !important; box-shadow: 3px 3px 0 var(--ink) !important; }
.stApp .st-key-g-next [data-testid="stButton"] button:hover p,
.stApp .st-key-g-next [data-testid="stButton"] button:hover [data-testid="stIconMaterial"] { color: var(--ink) !important; }
.stApp .st-key-g-back [data-testid="stButton"] button:disabled { opacity: .3; box-shadow: none !important; }
.st-key-g-navbar [class*="cta-start"] [data-testid="stPageLink"] a {
    padding: .35rem 1.2rem !important; min-height: 2.75rem; align-items: center; box-shadow: 3px 3px 0 var(--accent) !important;
}
/* Arrow keys work (shortcut="Left"/"Right"), but the key hint would repeat the arrow icon */
.st-key-g-navbar kbd { display: none !important; }

/* ---------- Shared slide pieces ---------- */
.g-kicker {
    display: inline-block; font-family: var(--font-mono); font-weight: 700; font-size: .72rem;
    letter-spacing: .12em; text-transform: uppercase; background: var(--ink); color: var(--accent);
    padding: .15rem .55rem; margin-bottom: .5rem;
}
.g-title {
    font-size: clamp(1.35rem, 2.4vw, 2.05rem) !important; line-height: 1.05 !important;
    margin: 0 0 .4rem !important; padding: 0 !important; max-width: 30ch;
}
.g-title-xl { font-size: clamp(2rem, 4.4vw, 3.4rem) !important; line-height: .98 !important; letter-spacing: -.04em; max-width: 16ch; }
.g-title mark { background: var(--accent); color: var(--ink); padding: 0 .12em; box-decoration-break: clone; -webkit-box-decoration-break: clone; }
.g-lead { font-size: 1rem; max-width: 60ch; color: #222; margin: 0 0 1rem; line-height: 1.45; }
.g-tag { font-family: var(--font-mono); font-weight: 700; font-size: .7rem; letter-spacing: .12em; text-transform: uppercase; margin-bottom: .4rem; }
.g-card { background: var(--surface); border: var(--border); box-shadow: 4px 4px 0 var(--ink); padding: .9rem 1rem; }
.g-icon { width: 2.4rem; height: 2.4rem; }

/* Start */
.g-flow { list-style: none; margin: 1.3rem 0 0 !important; padding: 0 !important; display: grid; grid-template-columns: repeat(5, 1fr); gap: 1.5rem; }
.g-flow li { position: relative; background: var(--surface); border: var(--border); box-shadow: 4px 4px 0 var(--ink); padding: .8rem; margin: 0; }
.g-flow li + li::before { content: "\2192"; position: absolute; left: -1.4rem; top: .9rem; font-weight: 700; font-size: 1.15rem; }
.g-flow-num { display: inline-grid; place-items: center; width: 2.2rem; height: 2.2rem; background: var(--ink); color: var(--accent); font-family: var(--font-mono); font-weight: 700; margin-bottom: .5rem; }
.g-flow b { display: block; text-transform: uppercase; font-size: .9rem; line-height: 1.2; margin-bottom: .25rem; }
.g-flow-text { font-size: .88rem; color: #333; line-height: 1.35; display: block; }
.g-tip { margin: 1.5rem 0 0; font-size: 1rem; }
.g-tip b { background: var(--ink); color: var(--accent); padding: .05rem .45rem; font-family: var(--font-mono); }

/* Get ready */
.g-ready { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem 1.2rem; max-width: 62rem; }
.g-ready-card { display: flex; gap: .9rem; align-items: center; }
.g-ready-card:nth-child(4n+1) .g-icon-box, .g-ready-card:nth-child(4n+4) .g-icon-box { background: var(--accent); }
.g-icon-box { flex: 0 0 auto; width: 3.1rem; height: 3.1rem; display: grid; place-items: center; border: var(--border); background: var(--surface); }
.g-icon-box .g-icon { width: 1.75rem; height: 1.75rem; }
.g-ready-card b { font-size: 1rem; text-transform: uppercase; }
.g-ready-card p { margin: .15rem 0 0; color: #333; font-size: .93rem; line-height: 1.35; }
.st-key-guide-practice {
    background: var(--ink); border: var(--border); padding: 0 1.1rem; gap: 1rem !important; max-width: 62rem;
    height: 4.2rem; flex-wrap: nowrap !important;
}
.g-practice-text { color: #DDD; font-size: .98rem; line-height: 1.4; }
.g-practice-text b { color: var(--accent); text-transform: uppercase; letter-spacing: .02em; margin-right: .4rem; }
.stApp .st-key-guide-practice [data-testid="stDownloadButton"] button { background: var(--accent) !important; box-shadow: 4px 4px 0 var(--surface) !important; }
.stApp .st-key-guide-practice [data-testid="stDownloadButton"] button:hover { background: var(--surface) !important; }

/* Steps */
.g-step-head { display: flex; gap: 1rem; align-items: center; margin-bottom: 1rem; }
.g-num {
    flex: 0 0 auto; width: 3.5rem; height: 3.5rem; display: grid; place-items: center; background: var(--ink);
    color: var(--accent); font-family: var(--font-mono); font-weight: 700; font-size: 1.65rem; box-shadow: 4px 4px 0 var(--accent);
}
.g-step-head .g-kicker { margin-bottom: .35rem; }
.g-step-head .g-title { margin: 0 !important; }
.g-io { display: grid; grid-template-columns: 1fr 2rem 1fr; gap: .6rem; align-items: start; max-width: 62rem; }
.g-io-arrow { align-self: center; text-align: center; font-size: 1.7rem; font-weight: 700; padding-top: 1.1rem; }
.g-chips { display: flex; flex-direction: column; gap: .5rem; }
.g-chip {
    display: flex; gap: .6rem; align-items: center; background: var(--c); border: var(--border);
    padding: .4rem .7rem; box-shadow: 3px 3px 0 var(--ink); line-height: 1.2; min-width: 0;
}
.g-chip b { display: block; text-transform: uppercase; font-size: .86rem; }
.g-chip code { display: block; font-size: .68rem !important; background: none !important; padding: 0 !important; }
.g-chip.g-plain { --c: var(--surface); }
.g-chip.g-plain span { display: block; font-size: .8rem; color: #444; }
.g-chip-icon { width: 1.4rem; height: 1.4rem; flex: 0 0 auto; }
.g-step-body { display: grid; grid-template-columns: 1.5fr 1fr; gap: 1.5rem; margin-top: 1.1rem; align-items: start; }
.g-actions { list-style: none; margin: 0 !important; padding: 0 !important; counter-reset: g; }
.g-actions li {
    counter-increment: g; display: flex; gap: .7rem; align-items: baseline; padding: .38rem 0; margin: 0 !important;
    border-bottom: 2px solid var(--ink); font-size: .95rem; line-height: 1.75;
}
.g-actions li:last-child { border-bottom: none; }
.g-actions li::before {
    content: counter(g); flex: 0 0 auto; width: 1.5rem; height: 1.5rem; display: inline-grid; place-items: center;
    background: var(--ink); color: var(--accent); font-family: var(--font-mono); font-weight: 700; font-size: .8rem;
}
.g-ui {
    border: 2px solid var(--ink); background: var(--surface); box-shadow: 2px 2px 0 var(--ink); padding: .02rem .35rem;
    font-weight: 700; font-size: .76rem; text-transform: uppercase; letter-spacing: .02em; margin: 0 .1rem; white-space: nowrap;
}
.g-key { font-family: var(--font-mono); font-weight: 700; background: var(--accent); padding: .02rem .35rem; border: 2px solid var(--ink); white-space: nowrap; }
.g-watch { background: var(--accent); border: var(--border); box-shadow: 4px 4px 0 var(--ink); padding: .8rem 1rem; }
.g-watch ul { margin: 0; padding-left: 1.05rem; }
.g-watch li { margin: .25rem 0; line-height: 1.4; font-size: .92rem; }

/* Print checklist */
.g-check { display: grid; gap: .55rem; max-width: 42rem; }
.g-check label {
    display: flex; gap: .9rem; align-items: center; background: var(--surface); border: var(--border);
    padding: .6rem .95rem; cursor: pointer; font-size: 1rem; font-weight: 500; box-shadow: 3px 3px 0 var(--ink);
}
.g-check input { appearance: none; -webkit-appearance: none; flex: 0 0 auto; width: 1.45rem; height: 1.45rem; border: 3px solid var(--ink); background: var(--surface); margin: 0; cursor: pointer; display: grid; place-items: center; }
.g-check input:checked { background: var(--ink); }
.g-check input:checked::after { content: "\2713"; color: var(--accent); font-weight: 700; font-size: .95rem; }
.g-check label:has(input:checked) { background: #E6FBEF; }

/* Stuck */
.g-faq { display: grid; grid-template-columns: 1fr 1fr; gap: .55rem 1rem; align-items: start; }
.g-faq details { background: var(--surface); border: var(--border); box-shadow: 3px 3px 0 var(--ink); }
.g-faq summary {
    cursor: pointer; list-style: none; padding: .55rem .85rem; font-weight: 700; font-size: .93rem;
    display: flex; justify-content: space-between; gap: .8rem; align-items: center;
}
.g-faq summary::-webkit-details-marker { display: none; }
.g-faq summary::after { content: "+"; font-family: var(--font-mono); font-size: 1.25rem; line-height: 1; }
.g-faq details[open] summary { background: var(--accent); border-bottom: var(--border); }
.g-faq details[open] summary::after { content: "\2212"; }
.g-faq details p { margin: 0; padding: .7rem .85rem; line-height: 1.5; font-size: .93rem; }

/* ---------- Smaller screens ---------- */
/* Short laptop screens (a 1366x768 laptop shows ~650 px of page): tighter, so every slide still fits */
@media (min-width: 641px) and (max-height: 760px) {
    :root { --g-chrome: 13.4rem; --g-practice: 4.75rem; }
    .st-key-g-navbar [class*="cta-start"] [data-testid="stPageLink"] a { min-height: 2.4rem; padding: .25rem 1.1rem !important; }
    [data-testid="stMainBlockContainer"]:has(.g-slide) { padding-top: 4.2rem !important; }
    [data-testid="stMainBlockContainer"]:has(.g-slide) > [data-testid="stVerticalBlock"] { gap: .55rem; }
    .stApp .st-key-g-chips [data-testid="stButton"] button { min-height: 2rem; }
    .stApp .st-key-g-back [data-testid="stButton"] button,
    .stApp .st-key-g-next [data-testid="stButton"] button { min-height: 2.4rem; padding: .25rem 1.1rem; }
    .st-key-g-navbar { padding: .3rem .5rem; }
    .g-kicker { margin-bottom: .35rem; font-size: .68rem; }
    .g-title { font-size: clamp(1.25rem, 2vw, 1.6rem) !important; }
    .g-title-xl { font-size: clamp(1.9rem, 3.4vw, 2.7rem) !important; }
    .g-lead { margin-bottom: .7rem; font-size: .95rem; }
    .g-flow { margin-top: .9rem !important; }
    .g-tip { margin-top: 1rem; }
    .g-step-head { margin-bottom: .7rem; }
    .g-num { width: 3rem; height: 3rem; font-size: 1.4rem; }
    .g-chips { flex-direction: row; }
    .g-chip { flex: 1 1 0; }
    .g-step-body { margin-top: .8rem; }
    .g-actions li { padding: .22rem 0; line-height: 1.6; }
    .g-watch { padding: .6rem .85rem; }
    .g-check label { padding: .45rem .9rem; }
    .g-faq summary { padding: .45rem .8rem; }
}
@media (max-width: 1150px) {
    .g-flow { grid-template-columns: repeat(3, 1fr); gap: 1rem; }
    .g-flow li + li::before { display: none; }
    .g-ui { white-space: normal; }
}
@media (max-width: 900px) {
    .g-step-body { grid-template-columns: 1fr; gap: 1rem; }
    .g-ready { grid-template-columns: 1fr; }
}
@media (max-width: 640px) {
    [data-testid="stMainBlockContainer"]:has(.g-slide) { padding-top: 3.5rem !important; }
    div:has(> .st-key-g-chips) { display: none !important; }
    div:has(> .st-key-g-navbar) { bottom: 0; }
    /* The app's phone step bar stays (a way out of the guide), just slimmer here */
    .stApp:has(.g-slide) .st-key-stepbar { margin-bottom: 0 !important; }
    .stApp:has(.g-slide) [class*="st-key-stepbar-"] [data-testid="stPageLink"] a { min-height: 38px !important; }
    .g-slide { min-height: 0; }
    .st-key-g-navbar { padding: .4rem; gap: .5rem !important; flex-wrap: nowrap !important; box-shadow: 0 -4px 0 var(--paper); }
    .st-key-g-navbar > * { min-width: 0; }
    .st-key-g-navbar > [data-testid="stElementContainer"]:first-child,
    .st-key-g-navbar > [data-testid="stElementContainer"]:last-child { flex: 0 0 auto; width: auto !important; }
    .stApp .st-key-g-back [data-testid="stButton"] button,
    .stApp .st-key-g-next [data-testid="stButton"] button { padding: .35rem .85rem; min-height: 2.9rem; width: auto; }
    .g-count span { display: none; }
    /* Last slide: "Start generating" needs the room, and says this is the end anyway */
    .st-key-g-navbar:has([class*="cta-start"]) > [data-testid="stElementContainer"]:has(.g-count) { display: none; }
    .st-key-g-navbar > [data-testid="stLayoutWrapper"]:last-child { flex: 1 1 auto !important; width: auto !important; }
    .st-key-g-navbar [class*="cta-start"] [data-testid="stPageLink"] a { padding: .35rem .7rem !important; min-height: 2.9rem; }
    .st-key-g-navbar [class*="cta-start"] [data-testid="stPageLink"] a p { font-size: .95rem !important; }
    .g-title-xl { font-size: 2rem !important; }
    .g-lead { font-size: .97rem; margin-bottom: .8rem; }
    .g-flow { grid-template-columns: 1fr; gap: .5rem; margin-top: .9rem !important; }
    .g-flow li { display: flex; gap: .75rem; align-items: center; padding: .5rem .65rem; box-shadow: 3px 3px 0 var(--ink); }
    .g-flow-num { margin: 0; flex: 0 0 auto; width: 2rem; height: 2rem; }
    .g-flow-text { font-size: .84rem; }
    .g-tip { margin-top: 1rem; font-size: .95rem; }
    .g-ready { gap: .6rem; }
    .g-ready-card { padding: .6rem .75rem; box-shadow: 3px 3px 0 var(--ink); }
    .g-icon-box { width: 2.6rem; height: 2.6rem; }
    .g-icon-box .g-icon { width: 1.5rem; height: 1.5rem; }
    .st-key-guide-practice { flex-wrap: wrap !important; padding: .7rem .8rem; height: auto; }
    .g-step-head { gap: .75rem; margin-bottom: .55rem; }
    .g-num { width: 2.9rem; height: 2.9rem; font-size: 1.35rem; box-shadow: 3px 3px 0 var(--accent); }
    .g-io { grid-template-columns: 1fr 1fr; gap: .5rem; }
    .g-io-arrow { display: none; }
    .g-chip { padding: .35rem .5rem; gap: .4rem; }
    .g-chip-icon { display: none; }
    .g-chip b { font-size: .76rem; }
    .g-chip code { font-size: .6rem !important; }
    .g-step-body { margin-top: .9rem; }
    .g-actions li { font-size: .92rem; line-height: 1.7; padding: .32rem 0; }
    .g-watch { padding: .65rem .8rem; }
    .g-watch li { font-size: .88rem; }
    .g-faq { grid-template-columns: 1fr; gap: .35rem; }
    .g-faq summary { padding: .4rem .65rem; font-size: .86rem; }
    /* Tighter type on phones, so most slides fit one screen */
    .g-kicker { font-size: .62rem; margin-bottom: .3rem; }
    .g-title { font-size: 1.2rem !important; }
    .g-title-xl { font-size: 1.75rem !important; }
    .g-lead { font-size: .9rem; margin-bottom: .6rem; line-height: 1.4; }
    .g-flow li { padding: .4rem .6rem; }
    .g-flow-num { width: 1.8rem; height: 1.8rem; font-size: .9rem; }
    .g-flow b { font-size: .82rem; margin-bottom: .1rem; }
    .g-ready-card p { font-size: .84rem; }
    .g-ready-card b { font-size: .9rem; }
    .g-icon-box { width: 2.3rem; height: 2.3rem; }
    .g-practice-text { font-size: .86rem; }
    .g-num { width: 2.6rem; height: 2.6rem; font-size: 1.2rem; }
    .g-ui { font-size: .68rem; }
    .g-actions li { font-size: .88rem; line-height: 1.6; padding: .25rem 0; }
    .g-step-body { margin-top: .55rem; gap: .7rem; }
    .g-watch li { font-size: .84rem; margin: .15rem 0; }
    .g-check label { padding: .45rem .7rem; font-size: .92rem; }
}
""" + EXTRA_CSS + """</style>
"""
