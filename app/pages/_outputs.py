"""Everything the exam office prints or shares, built from one SeatingPlan.

- room charts       one A4 page per room: the bench grid as the invigilator sees it
- notice board      one box per class: which room each roll range goes to
- room sheets       per room: question papers to bring (counts) + attendance with signatures
- paper count       rooms x papers table for distributing question-paper packets
- seat finder       one offline HTML page: type a roll number, see room/bench/seat
- workbook          all of the above as Excel sheets
- absentee report   after the exam: present/absent per paper

Plain functions of the plan; no Streamlit. Every value is HTML-escaped.
"""
import html
import io
import json
from collections import OrderedDict
from dataclasses import dataclass

import pandas as pd

from pages._engine import SeatingPlan, natural_key
from pages._model import compress_ids


@dataclass
class Heading:
    school: str = ""
    exam: str = ""
    date_label: str = ""     # "07-10-2026 · FN"


def _e(text) -> str:
    return html.escape(str(text), quote=True)


PRINT_CSS = """
* { box-sizing: border-box; }
body { font-family: Arial, Helvetica, sans-serif; color: #000; margin: 0; background: #fff; }
.page { width: 190mm; margin: 0 auto; padding: 8mm 0; page-break-after: always; }
.page:last-child { page-break-after: auto; }
.head { text-align: center; border-bottom: 3px solid #000; padding-bottom: 6px; margin-bottom: 10px; }
.head .school { font-size: 17px; font-weight: 700; text-transform: uppercase; }
.head .exam { font-size: 13px; margin-top: 2px; }
.head .title { font-size: 26px; font-weight: 800; margin-top: 6px; letter-spacing: .02em; }
.muted { color: #444; font-size: 11px; }
table { border-collapse: collapse; width: 100%; font-size: 12px; }
th, td { border: 1.5px solid #000; padding: 4px 6px; text-align: left; vertical-align: top; }
th { background: #FFE600; text-transform: uppercase; font-size: 10.5px; letter-spacing: .04em; }
.num { text-align: right; font-variant-numeric: tabular-nums; }
.board { border: 3px solid #000; background: #000; color: #FFE600; text-align: center; font-weight: 700;
         letter-spacing: .3em; font-size: 12px; padding: 4px; margin: 0 auto 10px; width: 50%; }
.grid { display: flex; gap: 7px; justify-content: center; }
.col { display: flex; flex-direction: column; gap: 6px; flex: 1 1 0; min-width: 0; }
.bench { border: 2px solid #000; }
.bench-no { font-size: 9px; font-weight: 700; background: #eee; border-bottom: 1.5px solid #000; padding: 1px 4px; }
.seats { display: flex; }
.seat { flex: 1 1 0; min-width: 0; padding: 4px 2px; text-align: center; border-left: 1.5px dashed #777; }
.seat:first-child { border-left: none; }
.seat b { display: block; font-size: 12px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.seat span { display: block; font-size: 8.5px; color: #333; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.seat.empty b { color: #bbb; }
.legend { display: flex; flex-wrap: wrap; gap: 4px 14px; font-size: 11px; margin: 8px 0 0; }
.legend i { display: inline-block; width: 11px; height: 11px; border: 1.5px solid #000; margin-right: 4px; vertical-align: -1px; }
.boxes { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.box { border: 2.5px solid #000; break-inside: avoid; }
.box h3 { margin: 0; padding: 5px 8px; font-size: 16px; border-bottom: 2.5px solid #000; }
.box table { font-size: 12px; }
.box td, .box th { border-width: 1px; }
.sign { display: flex; justify-content: space-between; margin-top: 18px; font-size: 12px; }
.sign div { border-top: 1.5px solid #000; padding-top: 3px; width: 45%; }
.total td { font-weight: 700; background: #f2f2f2; }
@media print { .page { width: auto; padding: 0; } body { -webkit-print-color-adjust: exact; print-color-adjust: exact; } }
"""

# Paper colours on the charts: soft, readable in black-and-white too (subject name is always printed)
PAPER_COLOURS = ["#FFE600", "#9FD3FF", "#FFB3DA", "#A8F0C6", "#FFD09A", "#D6C4FF", "#E2E2E2", "#B8E6E6"]


def _document(title: str, body: str, extra_css: str = "") -> str:
    return (f"<!doctype html><html><head><meta charset='utf-8'><title>{_e(title)}</title>"
            f"<meta name='viewport' content='width=device-width, initial-scale=1'>"
            f"<style>{PRINT_CSS}{extra_css}</style></head><body>{body}</body></html>")


def _head(h: Heading, title: str) -> str:
    exam = " · ".join(x for x in [h.exam, h.date_label] if x)
    return (f"<div class='head'><div class='school'>{_e(h.school or 'Exam seating')}</div>"
            f"<div class='exam'>{_e(exam)}</div><div class='title'>{_e(title)}</div></div>")


def paper_colours(plan: SeatingPlan) -> dict[str, str]:
    keys = sorted(plan.papers, key=natural_key)
    return {k: PAPER_COLOURS[i % len(PAPER_COLOURS)] for i, k in enumerate(keys)}


def subject_of(paper_key: str) -> str:
    return paper_key.split(" · ", 1)[-1]


# ---------- Room charts ----------

def room_charts_html(plan: SeatingPlan, h: Heading) -> str:
    colours = paper_colours(plan)
    pages = []
    for rp in plan.rooms:
        counts = rp.count_by_paper()
        legend = "".join(f"<span><i style='background:{colours[k]}'></i>{_e(k)}: <b>{n}</b></span>"
                         for k, n in sorted(counts.items(), key=lambda kv: natural_key(kv[0])))
        columns: OrderedDict = OrderedDict()
        for b in rp.benches:
            columns.setdefault(b.column, []).append(b)
        cols_html = []
        for benches in columns.values():
            items = []
            for b in benches:
                seats = []
                for i, s in enumerate(b.seats):
                    if s is None:
                        seats.append("<div class='seat empty'><b>—</b><span>&nbsp;</span></div>")
                    else:
                        seats.append(f"<div class='seat' style='background:{colours[s.paper]}'>"
                                     f"<b>{_e(s.code)}</b><span>{_e(subject_of(s.paper))}</span></div>")
                label = f"Row {b.number}" if plan.per_bench == 1 else f"Bench {b.number}"
                items.append(f"<div class='bench'><div class='bench-no'>{label}</div>"
                             f"<div class='seats'>{''.join(seats)}</div></div>")
            cols_html.append(f"<div class='col'>{''.join(items)}</div>")
        pages.append(f"<div class='page'>{_head(h, 'ROOM ' + rp.room.name)}"
                     f"<div class='board'>BOARD</div><div class='grid'>{''.join(cols_html)}</div>"
                     f"<div class='legend'>{legend}<span>Total: <b>{len(rp.students)}</b></span></div></div>")
    return _document("Room seating charts", "".join(pages))


# ---------- Notice board (class-wise) ----------

def class_rooms(plan: SeatingPlan) -> dict[str, list[tuple[str, list[str], str]]]:
    """class label -> [(room, [ids], papers), ...] in room order - one row per class per room,
    so a division writing two papers today (language day) still reads as one room range."""
    out: dict[str, list] = {}
    for rp in plan.rooms:
        per_class: OrderedDict = OrderedDict()
        for b in rp.benches:
            for s in b.seats:
                if s is not None:
                    ids, papers = per_class.setdefault(s.class_label, ([], []))
                    ids.append(s.sid)
                    if s.paper not in papers:
                        papers.append(s.paper)
        for label, (ids, papers) in per_class.items():
            out.setdefault(label, []).append((rp.room.name, ids, ", ".join(subject_of(p) for p in papers)))
    return dict(sorted(out.items(), key=lambda kv: natural_key(kv[0])))


def notice_board_html(plan: SeatingPlan, h: Heading) -> str:
    boxes = []
    for label, rows in class_rooms(plan).items():
        body = "".join(f"<tr><td><b>{_e(room)}</b></td><td>{_e(compress_ids(ids))}</td>"
                       f"<td class='num'>{len(ids)}</td></tr>" for room, ids, _paper in rows)
        boxes.append(f"<div class='box'><h3>{_e(label)}</h3><table><tr><th>Room</th><th>Roll / Adm. No.</th>"
                     f"<th class='num'>No.</th></tr>{body}</table></div>")
    return _document("Notice board", f"<div class='page'>{_head(h, 'SEATING ARRANGEMENT')}"
                                     f"<div class='boxes'>{''.join(boxes)}</div></div>")


# ---------- Question paper counts ----------

def paper_count_frame(plan: SeatingPlan) -> pd.DataFrame:
    papers = sorted(plan.papers, key=natural_key)
    rows = []
    for rp in plan.rooms:
        c = rp.count_by_paper()
        rows.append({"Room": rp.room.name, **{p: c.get(p, 0) for p in papers}, "Total": len(rp.students)})
    df = pd.DataFrame(rows, columns=["Room", *papers, "Total"])
    if not df.empty:
        total = {"Room": "Total", **{p: int(df[p].sum()) for p in papers}, "Total": int(df["Total"].sum())}
        df = pd.concat([df, pd.DataFrame([total])], ignore_index=True)
    return df


def paper_count_html(plan: SeatingPlan, h: Heading) -> str:
    df = paper_count_frame(plan)
    head = "".join(f"<th class='num'>{_e(c)}</th>" if c != "Room" else "<th>Room</th>" for c in df.columns)
    body = []
    for _, r in df.iterrows():
        cls = " class='total'" if r["Room"] == "Total" else ""
        cells = "".join(f"<td>{_e(v)}</td>" if c == "Room" else f"<td class='num'>{'' if v == 0 else _e(v)}</td>"
                        for c, v in r.items())
        body.append(f"<tr{cls}>{cells}</tr>")
    return _document("Question paper count", f"<div class='page'>{_head(h, 'QUESTION PAPER COUNT')}"
                                             f"<table><tr>{head}</tr>{''.join(body)}</table></div>")


# ---------- Room sheets: papers to bring + attendance ----------

def room_sheets_html(plan: SeatingPlan, h: Heading, invigilators: dict[str, str] | None = None) -> str:
    invigilators = invigilators or {}
    pages = []
    for rp in plan.rooms:
        per: OrderedDict = OrderedDict()
        for b in rp.benches:
            for s in b.seats:
                if s is not None:
                    per.setdefault((s.paper, s.class_label), []).append(s.sid)
        papers_rows = "".join(
            f"<tr><td>{_e(paper)}</td><td>{_e(label)}</td><td>{_e(compress_ids(ids))}</td><td class='num'>{len(ids)}</td></tr>"
            for (paper, label), ids in sorted(per.items(), key=lambda kv: (natural_key(kv[0][0]), natural_key(kv[0][1]))))
        attendance = []
        n = 0
        for b in rp.benches:
            for i, s in enumerate(b.seats):
                if s is None:
                    continue
                n += 1
                where = f"Row {b.number}, desk {i + 1}" if plan.per_bench == 1 else f"Bench {b.number}, {b.seat_name(i, plan.per_bench)}"
                attendance.append(f"<tr><td class='num'>{n}</td><td>{_e(where)}</td><td><b>{_e(s.code)}</b></td>"
                                  f"<td>{_e(subject_of(s.paper))}</td><td style='width:30%'></td><td style='width:9%'></td></tr>")
        teacher = invigilators.get(rp.room.name, "")
        pages.append(
            f"<div class='page'>{_head(h, 'ROOM ' + rp.room.name)}"
            f"<p class='muted'>Invigilator: <b>{_e(teacher) or '______________________'}</b></p>"
            f"<h4 style='margin:8px 0 4px'>QUESTION PAPERS FOR THIS ROOM</h4>"
            f"<table><tr><th>Paper</th><th>Class</th><th>Roll / Adm. No.</th><th class='num'>Papers</th></tr>{papers_rows}"
            f"<tr class='total'><td colspan='3'>Total</td><td class='num'>{len(rp.students)}</td></tr></table>"
            f"<h4 style='margin:12px 0 4px'>ATTENDANCE</h4>"
            f"<table><tr><th class='num'>#</th><th>Seat</th><th>Student</th><th>Paper</th><th>Signature</th><th>Absent</th></tr>"
            f"{''.join(attendance)}</table>"
            f"<div class='sign'><div>Present: ____ &nbsp; Absent: ____</div><div>Invigilator's signature</div></div></div>")
    return _document("Room sheets", "".join(pages))


# ---------- Seat finder (one offline HTML file) ----------

SEAT_FINDER_JS = r"""
const seats = JSON.parse(document.getElementById('seat-data').textContent);
const box = document.getElementById('q'), out = document.getElementById('out');
const norm = t => t.toUpperCase().replace(/[^A-Z0-9+]/g, '');
function find() {
  const q = norm(box.value);
  if (!q) { out.innerHTML = ''; return; }
  const hits = seats.filter(s => norm(s[0]) === q || norm(s[0]).endsWith(q) && q.length >= 3).slice(0, 8);
  out.innerHTML = hits.length ? hits.map(s =>
    `<div class="hit"><div class="code">${s[0]}</div><div class="where"><b>Room ${s[1]}</b><span>${s[2]} · ${s[3]}</span><span>${s[4]}</span></div></div>`).join('')
    : '<p class="none">Not found. Type your class and roll number, like 8A-12.</p>';
}
box.addEventListener('input', find);
"""

SEAT_FINDER_CSS = """
body { background: #F4F1EA; padding: 16px; }
.wrap { max-width: 520px; margin: 0 auto; }
h1 { font-size: 26px; margin: 4px 0 2px; text-transform: uppercase; }
.sub { margin: 0 0 14px; font-size: 14px; }
input { width: 100%; font-size: 22px; padding: 12px; border: 3px solid #000; box-shadow: 4px 4px 0 #000; outline: none; }
input:focus { background: #FFFBD6; }
.hit { display: flex; gap: 12px; align-items: center; background: #fff; border: 3px solid #000; box-shadow: 4px 4px 0 #000; margin-top: 14px; padding: 12px; }
.code { background: #000; color: #FFE600; font-weight: 700; font-size: 18px; padding: 8px 10px; }
.where b { display: block; font-size: 22px; }
.where span { display: block; font-size: 14px; }
.none { font-weight: 700; }
"""


def seat_finder_html(plan: SeatingPlan, h: Heading) -> str:
    rows = []
    for code, (room, bench, seat) in plan.seat_of().items():
        rows.append([code, room, f"Row {bench}" if plan.per_bench == 1 else f"Bench {bench}", seat, ""])
    paper_by_code = {s.code: s.paper for rp in plan.rooms for s in rp.students}
    for r in rows:
        r[4] = paper_by_code[r[0]]
    data = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")
    exam = " · ".join(x for x in [h.exam, h.date_label] if x)
    body = (f"<div class='wrap'><h1>Find my seat</h1><p class='sub'><b>{_e(h.school)}</b><br>{_e(exam)}</p>"
            f"<input id='q' placeholder='Class and roll no., e.g. 8A-12' autocomplete='off' autofocus>"
            f"<div id='out'></div></div><script type='application/json' id='seat-data'>{data}</script>"
            f"<script>{SEAT_FINDER_JS}</script>")
    return _document("Find my seat", body, SEAT_FINDER_CSS)


# ---------- Excel workbook ----------

def seating_frame(plan: SeatingPlan) -> pd.DataFrame:
    rows = []
    for rp in plan.rooms:
        for b in rp.benches:
            for i, s in enumerate(b.seats):
                if s is not None:
                    rows.append({"Room": rp.room.name, "Bench": b.number, "Seat": b.seat_name(i, plan.per_bench),
                                 "Class": s.class_label, "Roll / Adm. No.": s.sid, "Paper": s.paper})
    return pd.DataFrame(rows, columns=["Room", "Bench", "Seat", "Class", "Roll / Adm. No.", "Paper"])


def notice_frame(plan: SeatingPlan) -> pd.DataFrame:
    rows = [{"Class": label, "Room": room, "Roll / Adm. No.": compress_ids(ids), "Students": len(ids), "Paper": paper}
            for label, items in class_rooms(plan).items() for room, ids, paper in items]
    return pd.DataFrame(rows, columns=["Class", "Room", "Roll / Adm. No.", "Students", "Paper"])


def workbook_bytes(plan: SeatingPlan, invigilators: dict[str, str] | None = None,
                   duty_chart: pd.DataFrame | None = None) -> bytes:
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        seating_frame(plan).to_excel(writer, index=False, sheet_name="Seating")
        notice_frame(plan).to_excel(writer, index=False, sheet_name="Notice board")
        paper_count_frame(plan).to_excel(writer, index=False, sheet_name="Question papers")
        pd.DataFrame([{"Room": rp.room.name, "Invigilator": (invigilators or {}).get(rp.room.name, ""),
                       "Students": len(rp.students)} for rp in plan.rooms]).to_excel(
            writer, index=False, sheet_name="Invigilators")
        if duty_chart is not None and not duty_chart.empty:
            duty_chart.to_excel(writer, index=False, sheet_name="Duty chart (whole exam)")
    return buffer.getvalue()


# ---------- Door sheets: what to paste on each room's door ----------

DOOR_CSS = """
.door td, .door th { font-size: 20px; padding: 10px 12px; }
.door th { font-size: 14px; }
.door .total td { font-size: 22px; }
.door-note { margin-top: 14px; font-size: 14px; }
"""


def door_sheets_html(plan: SeatingPlan, h: Heading) -> str:
    pages = []
    for rp in plan.rooms:
        per: OrderedDict = OrderedDict()
        for s in rp.students:
            per.setdefault(s.class_label, []).append(s.sid)
        rows = "".join(f"<tr><td><b>{_e(label)}</b></td><td>{_e(compress_ids(ids))}</td><td class='num'>{len(ids)}</td></tr>"
                       for label, ids in sorted(per.items(), key=lambda kv: natural_key(kv[0])))
        pages.append(f"<div class='page'>{_head(h, 'ROOM ' + rp.room.name)}<table class='door'>"
                     f"<tr><th>Class</th><th>Roll / Adm. No.</th><th class='num'>Students</th></tr>{rows}"
                     f"<tr class='total'><td colspan='2'>Total</td><td class='num'>{len(rp.students)}</td></tr></table>"
                     f"<p class='door-note'>Find your number above. Your seat: see the chart inside the room.</p></div>")
    return _document("Door sheets", "".join(pages), DOOR_CSS)


# ---------- Duty chart: invigilators for the whole exam ----------

def duty_chart_html(chart: pd.DataFrame, h: Heading) -> str:
    sessions = [c for c in chart.columns if c not in ("Teacher", "Duties")]
    head = "<th>Teacher</th>" + "".join(f"<th>{_e(c)}</th>" for c in sessions) + "<th class='num'>Duties</th>"
    body = "".join(
        "<tr><td><b>" + _e(r["Teacher"]) + "</b></td>" + "".join(f"<td>{_e(r[c])}</td>" for c in sessions)
        + f"<td class='num'>{r['Duties']}</td></tr>" for _, r in chart.iterrows())
    whole = Heading(school=h.school, exam=h.exam, date_label="")
    css = "@page { size: A4 landscape; } .page { width: 277mm; } td, th { text-align: center; } td:first-child { text-align: left; }"
    return _document("Duty chart", f"<div class='page'>{_head(whole, 'INVIGILATION DUTIES')}<table><tr>{head}</tr>{body}</table>"
                                   f"<div class='sign'><div>Exam convener</div><div>Headmaster / Principal</div></div></div>", css)


# ---------- After the exam: absentees ----------

def absentee_frame(plan: SeatingPlan, absent_codes: set[str]) -> pd.DataFrame:
    per: OrderedDict = OrderedDict()
    for rp in plan.rooms:
        for s in rp.students:
            row = per.setdefault((s.paper, s.class_label), {"present": 0, "absent": []})
            if s.code in absent_codes:
                row["absent"].append(s.sid)
            else:
                row["present"] += 1
    rows = [{"Paper": paper, "Class": label, "Strength": d["present"] + len(d["absent"]), "Present": d["present"],
             "Absent": len(d["absent"]), "Absentees": compress_ids(d["absent"])}
            for (paper, label), d in sorted(per.items(), key=lambda kv: (natural_key(kv[0][0]), natural_key(kv[0][1])))]
    return pd.DataFrame(rows, columns=["Paper", "Class", "Strength", "Present", "Absent", "Absentees"])


INCIDENT_COLUMNS = ["Room", "Student", "What happened", "Action taken"]


def absentee_html(plan: SeatingPlan, h: Heading, absent_codes: set[str], incidents: list[dict] | None = None) -> str:
    """The absentee statement, followed by the incident (malpractice) log when there is one."""
    df = absentee_frame(plan, absent_codes)
    body = "".join(f"<tr><td>{_e(r.Paper)}</td><td>{_e(r.Class)}</td><td class='num'>{r.Strength}</td>"
                   f"<td class='num'>{r.Present}</td><td class='num'>{r.Absent}</td><td>{_e(r.Absentees)}</td></tr>"
                   for r in df.itertuples())
    total = (f"<tr class='total'><td colspan='2'>Total</td><td class='num'>{int(df.Strength.sum())}</td>"
             f"<td class='num'>{int(df.Present.sum())}</td><td class='num'>{int(df.Absent.sum())}</td><td></td></tr>")
    log = ""
    if incidents:
        rows = "".join("<tr>" + "".join(f"<td>{_e(i.get(c, ''))}</td>" for c in INCIDENT_COLUMNS) + "</tr>" for i in incidents)
        log = ("<h4 style='margin:16px 0 4px'>INCIDENTS (MALPRACTICE LOG)</h4><table><tr>"
               + "".join(f"<th>{c}</th>" for c in INCIDENT_COLUMNS) + f"</tr>{rows}</table>")
    return _document("Absentee statement", f"<div class='page'>{_head(h, 'ABSENTEE STATEMENT')}<table><tr><th>Paper</th>"
                                           f"<th>Class</th><th class='num'>Strength</th><th class='num'>Present</th>"
                                           f"<th class='num'>Absent</th><th>Absentees</th></tr>{body}{total}</table>{log}"
                                           f"<div class='sign'><div>Prepared by</div><div>Chief Superintendent / HM</div></div></div>")
