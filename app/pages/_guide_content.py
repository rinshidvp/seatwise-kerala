"""Everything the Guide says, as plain data.

Wording lives here and layout in _guide_render.py. On-screen labels quoted in
STEPS are written [[Label]] (drawn as a button chip) and tests/test_guide.py
checks each still appears on its page, so a renamed button can't leave the
guide stale. {{Key}} marks a keyboard key.
"""
import re

MARKUP_RE = re.compile(r"\[\[(.+?)\]\]|\{\{(.+?)\}\}")


def ui_labels(action: str) -> list[str]:
    """The on-screen labels an action quotes, e.g. ['Generate seating']."""
    return [label for label, _key in MARKUP_RE.findall(action) if label]


READY = [
    {"icon": "door", "title": "Your exam rooms", "text": "Room numbers, and how many benches in each (columns × front to back)."},
    {"icon": "doc", "title": "Division strengths", "text": "Each division and how many students. Roll numbers 1 to strength are used."},
    {"icon": "code", "title": "Today's papers", "text": "Which subject each standard writes this session (FN or AN)."},
    {"icon": "date", "title": "Teachers (optional)", "text": "Names for invigilation duty - shared out over the rooms."},
]

STEPS = [
    {
        "number": 1, "page": "pages/1_School_and_Rooms.py", "name": "School & Rooms",
        "headline": "Set up your school once",
        "give": [("Room numbers and benches", "e.g. 101-116, 2 columns of 6")],
        "get": [("School file", "load it again next exam")],
        "actions": [
            "Type the [[School name]] and pick the [[Type of institution]]",
            "Choose [[Students per bench in the exam]]: 2 in high school, 3 in higher secondary",
            "List the rooms, or use [[Add many rooms at once]]",
            "Click [[Download school file]] to keep it for next time",
        ],
        "watch": [
            "Rooms are filled in the order of the table: put the rooms you prefer first.",
            "Next exam, start with [[Already set up? Load your school file]].",
        ],
    },
    {
        "number": 2, "page": "pages/2_Classes.py", "name": "Classes",
        "headline": "Every division and its strength",
        "give": [("Divisions and strength", "e.g. 8A: 38, 8B: 41")],
        "get": [("Roll numbers", "1 to strength, minus those not writing")],
        "actions": [
            "Add rows, or use [[Add all divisions of a class at once]]",
            "In [[Not writing]], type roll numbers to leave out, like 13, 27-28",
            "Optional: a division can use [[Admission numbers]] instead of roll numbers",
        ],
        "watch": [
            "Strength = the highest roll number in the division.",
            "Leave out students with TC or long absence, so no seat is wasted.",
        ],
    },
    {
        "number": 3, "page": "pages/3_Todays_Exam.py", "name": "Today's Exam",
        "headline": "Who writes which paper today",
        "give": [("Today's timetable", "the subject of each standard")],
        "get": [("Papers", "one per standard and subject")],
        "actions": [
            "Type the [[Exam name]], [[Date]] and [[Session]]",
            "For each division, tick [[Writes today]] and type the [[Paper]]",
            "Second-language day? In [[Other papers]] type: Hindi: 30-36; Arabic: 37, 38",
            "Check the green “Enough room” message",
        ],
        "watch": [
            "8A and 8B writing English share one question paper, so they never sit side by side either.",
            "Red “Not enough room”? Add rooms in Step 01.",
        ],
    },
    {
        "number": 4, "page": "pages/4_Seating.py", "name": "Seating",
        "headline": "Seat everyone, then check",
        "give": [("Rooms, classes and papers", "from Steps 01-03")],
        "get": [("The seating", "room by room, bench by bench")],
        "actions": [
            "Click [[Generate seating]]",
            "Read the [[Rule check]]: every line should be ✅",
            "Look at each room under [[Rooms]]",
        ],
        "watch": [
            "Changed anything in Steps 01-03? Click [[Generate again]].",
            "⚠️ on classmates means a division writes two papers today and had to share benches - allowed.",
        ],
    },
    {
        "number": 5, "page": "pages/5_Print.py", "name": "Print",
        "headline": "Print charts, notice board and paper counts",
        "give": [("Teachers", "for invigilation, optional")],
        "get": [("Everything to print", "plus a seat finder for students")],
        "actions": [
            "Check the [[Invigilators]] for each room",
            "[[Download]] the room charts, notice board, room sheets and question paper count",
            "Open each file and press {{Ctrl + P}}",
            "Share [[Find my seat]] in the class WhatsApp groups",
        ],
        "watch": [
            "Room sheets list the question papers each room needs - use them to make the packets.",
            "Find my seat works offline: it is one file, no internet needed.",
        ],
    },
    {
        "number": 6, "page": "pages/6_After_the_Exam.py", "name": "After the Exam",
        "headline": "The absentee statement",
        "give": [("Absentees", "from the room sheets")],
        "get": [("Absentee statement", "present and absent, paper by paper")],
        "actions": [
            "For each room, pick the absent students under [[Absentees, room by room]]",
            "Download the statement: [[Download statement (.html)]] or Excel",
        ],
        "watch": [
            "Strength, present and absent are counted for each paper and division.",
        ],
    },
]

RULE = {
    "good": [
        (["8 English", "9 Maths"], "Different standards - different papers"),
        (["+1 Physics", "+2 Chem", "+1 Physics"], "3 per bench: the side seats may share a paper"),
        (["8A Malayalam", "8A Hindi"], "Same class, different papers - allowed, avoided when possible"),
    ],
    "bad": [
        (["8A English", "8B English"], "Same paper: 8A and 8B both write the Std 8 English paper"),
        (["10 Hindi", "10 Hindi"], "Same paper side by side"),
    ],
    "note": "When one paper has more students than all the others together, its last students sit "
            "with an empty seat between them. That's why a room can show empty seats.",
}

PRINT_CHECKLIST = [
    "Step 04 Rule check: the first two lines show ✅",
    "Everyone seated: “Students seated” shows all of them",
    "Right exam name, date and FN / AN on the charts",
    "An invigilator for every room",
    "Print one page first to check it",
]

FAQ = [
    ("“Not enough room” in Step 03",
     "There are more students than usable seats. Same-paper students can't share a bench, so some seats stay "
     "empty. Add rooms in Step 01, or seat fewer students per paper in this session."),
    ("Why are some seats empty?",
     "When one paper has more students than all the other papers together, they can't all have a different "
     "neighbour. The app leaves an empty seat between them instead of seating them side by side."),
    ("Some students write a different language paper",
     "In Step 03, type it in “Other papers” for that division, e.g. Hindi: 30-36; Arabic: 37, 38. "
     "They become their own paper and are kept apart."),
    ("A student left (TC) or is on long leave",
     "In Step 02, type the roll number in “Not writing”. No seat is given to them."),
    ("We use admission numbers, not roll numbers",
     "In Step 02, part 2: pick the division and paste the numbers, or upload the class list file."),
    ("Can I change a seat by hand?",
     "Download the Excel workbook in Step 05 and edit it there - the app always re-seats everyone together, "
     "so every rule stays checked."),
    ("I closed the page - is my work lost?",
     "The school is kept if you downloaded the school file in Step 01: load it next time. The seating itself "
     "takes one click to make again."),
    ("Is student data stored anywhere?",
     "No. Only roll numbers and classes are used - no names - and nothing is saved online."),
    ("Higher secondary, 3 per bench?",
     "Pick “Higher Secondary” in Step 01. The bigger papers take the side seats, others the middle."),
    ("What does the student in front mean?",
     "Step 03 option: the app also tries to give the student in front a different paper, whenever that "
     "costs no extra seats."),
]
