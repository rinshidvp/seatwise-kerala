export const title = {
  eyebrow: "01 / 20 · SeatWise Kerala",
  topic: "SeatWise Kerala",
  tagline: "An Automated Exam Seating Allocator",
  subtitle: "KTU Zeroth Review Presentation · Socially Relevant Project",
  guideName: "Aneesh G Nath",
  department: "Computer Science – B Batch, 3rd Semester",
  collegeName: "TKM College of Engineering",
  deskCaption: "No two neighbours alike",
  heroImage: "/images/hero/exam-hall.png",
  heroCaption: "Invigilated, orderly, on time",
};

export const team = {
  eyebrow: "02 / 20 · Meet the Team",
  headline: "Four roles, one pipeline.",
  narrative: "Each of us owns a stage of the same problem — from the ground research behind it, to the algorithm that solves it, to the system that ships it.",
  groupPhoto: "/images/team/group.png",
};

export const introduction = {
  eyebrow: "03 / 20 · Introduction",
  headline: [
    "One exam hall, once, is easy.",
    "Every exam hall in Kerala, every cycle, is not.",
  ],
  lede:
    "Generalizing a single-college seating-allocation prototype into a platform any school, polytechnic or university in Kerala can use.",
  points: [
    "A seating-allocation prototype already exists — real code, not just a concept.",
    "Some phases run end-to-end; others are still in progress.",
    "Not yet deployed for a live exam cycle.",
    "This semester's proposal: generalize it from one college into a configurable platform.",
    "Any school, polytechnic, or university in Kerala could set it up and use it.",
  ],
  meta: "18 slides · KTU Zeroth Review",
  visual: "/images/decorative/teacher-before-after.png",
};

export const motivation = {
  eyebrow: "04 / 20 · Motivation & Ground Reality",
  headline: "We asked the people who deal with this firsthand.",
  narrative: [
    "A short, six-question survey — 20+ responses from principals to exam-cell staff, across multiple institutions.",
  ],
  whoAsked: {
    title: "Who we asked",
    groups: ["Teachers, every role", "Principal to exam-cell staff", "Multiple institutions"],
    target: "20+",
    targetLabel: "teacher responses collected",
  },
  earlySignal: {
    title: "Fieldwork status",
    disclaimer: "Field survey completed",
    bars: [
      { label: "Questionnaire defined", value: 100 },
      { label: "Audience groups identified", value: 100 },
      { label: "Institution mix planned", value: 100 },
      { label: "Response collection", value: 100 },
    ],
  },
  questions: [
    { num: "01", full: "How is seating decided today?" },
    { num: "02", full: "How often have you witnessed or suspected adjacency-enabled malpractice?" },
    { num: "03", full: "Approximately how long does it take to prepare a seating plan?" },
    { num: "04", full: "Is any seating record maintained after the examination?" },
    { num: "05", full: "Would a free, shared seating management tool be useful?" },
    { num: "06", full: "What's most annoying about seating logistics today?" },
  ],
};

export const surveyEvidence = {
  eyebrow: "05 / 20 · Survey, In the Field",
  headline: "We didn't just plan a survey — we went and ran it.",
  narrative: [
    "20+ responses collected from teachers spanning every role — principals, HODs, faculty, exam-cell staff, and administrators — gathered through direct video-call interviews, not just a form link dropped in a group chat.",
  ],
  // ILLUSTRATIVE — no digital response tally exists (data was collected live over Meet
  // interviews, not through the form), so these two values are placeholders for layout only.
  // Replace with the real tally from interview notes/recordings before presenting.
  statsDisclaimer: "Illustrative figures — pending final tally from interview notes",
  stats: [
    {
      value: 60, // ILLUSTRATIVE — replace with real share who answered Sometimes/Often/Very Often
      suffix: "%",
      label: "of respondents have witnessed or suspected adjacency-enabled malpractice firsthand",
    },
    {
      value: 90, // ILLUSTRATIVE — replace with real share who answered Yes
      suffix: "%",
      label: "said a free shared seating tool would help them right now",
    },
  ],
  photos: [
    { src: "/images/survey/photo-1.png", caption: "Video interview with Naseena, a teacher respondent" },
    { src: "/images/survey/photo-2.png", caption: "Video interview with Hummun Nisha, a teacher respondent" },
    { src: "/images/survey/photo-3.png", caption: "Video interview with Rema K R, a teacher respondent" },
    { src: "/images/survey/photo-4.png", caption: "Continuing the interview with Naseena" },
  ],
  callout:
    "This is what makes it socially relevant — not a hypothetical, but a problem real teachers, from classroom faculty to exam-cell staff, described to us directly.",
};

export const problem = {
  eyebrow: "06 / 20 · Problem Statement",
  headline: "Seating is still an entirely manual, exam-day task.",
  narrative: [
    "Every engineering college in Kerala re-solves this same seating problem alone, every exam cycle.",
    "Schools running SSLC and Plus Two board exams face it too — with even less administrative staff to spare.",
  ],
  stats: [
    { value: 150, suffix: "+", label: "colleges. Same problem, alone." },
    { value: 1000, suffix: "s", label: "schools. Even less staff." },
    { value: 0, suffix: "", label: "shared digital seat records." },
  ],
  trio: [
    {
      title: "Time",
      description: "Human error, every cycle",
      detail:
        "Hours of manual roster compilation and re-typing, repeated per exam cell — exactly where mistakes creep in.",
      variant: "default" as const,
    },
    {
      title: "Risk",
      description: "Branch clashes go unmanaged",
      detail:
        "Unconstrained adjacency between classmates is the easiest way to enable malpractice — handled ad hoc, if at all.",
      variant: "risk" as const,
    },
    {
      title: "Accountability",
      description: "Messy data, no record",
      detail:
        "Roll numbers arrive as unheadered spreadsheets from a dozen teachers, with no digital record to trust or investigate later.",
      variant: "default" as const,
    },
  ],
};

export const objectives = {
  eyebrow: "07 / 20 · Objectives",
  headline: "What this software must guarantee — not just automate.",
  narrative: [
    "Condensed from our KTU report objectives — each one is a guarantee the current manual process cannot make.",
  ],
  items: [
    {
      num: "01",
      title: "Configurable, multi-tenant engine",
      detail:
        "One engine any Kerala institution can onboard and configure without touching code.",
    },
    {
      num: "02",
      title: "Deterministic, auditable allocation",
      detail:
        "Hard physical-capacity compliance plus a configurable anti-collusion adjacency rule — replacing ad-hoc human judgment with an algorithm that gives the same correct answer every time.",
    },
    {
      num: "03",
      title: "Print-ready output, instantly",
      detail:
        "Standardized seating charts and a persistent digital record linking every student to a room, bench, and seat — generated in seconds, not hours.",
    },
    {
      num: "04",
      title: "Proven outside our own college",
      detail:
        "At least one pilot deployment beyond our home institution, with measured time and error reduction versus the manual baseline.",
    },
  ],
};

export const sdg = {
  eyebrow: "08 / 20 · Sustainable Development Goals",
  headline: "Two SDGs this project directly advances.",
  narrative: [
    "This is a Socially Relevant Project because the seating problem it removes is a public-sector-scale administrative burden, not a convenience feature for one college.",
  ],
  goals: [
    {
      num: "SDG 4",
      title: "Quality Education",
      detail:
        "Every hour an exam cell spends re-typing roll numbers by hand is an hour not spent on teaching, mentoring, or academic work. Automating seating gives that time back to the people actually responsible for education quality.",
    },
    {
      num: "SDG 9",
      title: "Industry, Innovation & Infrastructure",
      detail:
        "Exam administration in Kerala has no shared digital infrastructure today — every institution reinvents the same manual process alone. A configurable, multi-tenant platform is exactly the kind of shared digital infrastructure this goal calls for.",
    },
  ],
  callout:
    "The goal isn't a seating algorithm for its own sake — it's freeing staff time and building the digital infrastructure that Kerala's exam system doesn't have yet.",
};

export const feasibilityOverview = {
  eyebrow: "09 / 20 · Feasibility Study",
  headline: "Feasible today — technically and economically.",
  narrative: [
    "We evaluated feasibility the way our KTU report does: technical, economic, and operational.",
  ],
  cards: [
    {
      title: "Technical",
      points: [
        "Core allocation algorithm partly implemented as a prototype on Streamlit + Pandas — a mature, well-understood stack.",
        "Multi-tenant platform vision builds on Next.js and Python, both mature ecosystems.",
        "No unproven technology sits in the critical path.",
      ],
    },
    {
      title: "Economic",
      points: [
        "Near-zero infrastructure cost at pilot scale.",
        "Vercel, Supabase, and Render/Fly.io free tiers comfortably cover a KTU project and early pilots.",
        "Upgrade path needs no re-architecture once paying customers appear.",
      ],
    },
    {
      title: "Operational",
      points: [
        "Low training burden — an upload-a-file, download-a-chart workflow.",
        "Mirrors what exam cells already do today.",
        "No new mental model to learn.",
      ],
    },
  ],
};

export const feasibilityComparison = {
  eyebrow: "10 / 20 · Feasibility Study",
  headline: "What changes, concretely.",
  narrative: [
    "Same institution, same exam cycle — here's what the manual process costs today versus what SeatWise replaces it with.",
  ],
  comparison: {
    beforeLabel: "Manual process today",
    afterLabel: "With SeatWise",
    rows: [
      {
        label: "Seating prep time",
        before: "Hours per exam cycle, re-typed by hand",
        after: "Minutes — upload, compile, generate",
      },
      {
        label: "Adjacency / malpractice risk",
        before: "Ad hoc, rarely enforced",
        after: "Configurable anti-collusion constraint, every time",
      },
      {
        label: "Digital record",
        before: "None — no way to audit after the fact",
        after: "Persistent seat record per student, per exam",
      },
      {
        label: "Cost to run",
        before: "Staff hours, every cycle, every institution",
        after: "Free tier (Vercel + Supabase), same for every institution",
      },
    ],
  },
};

export const feasibilityDeployment = {
  eyebrow: "11 / 20 · Feasibility Study",
  headline: "Nothing exotic — proven tools, free tier.",
  narrative: [
    "Exam seating is a studied constraint-satisfaction problem — genetic optimizers, graph-colouring, and platforms like oPESA and SmartSeat all exist — but every prior approach targets one fixed institution. None ask what happens if any institution can configure itself into the same engine.",
  ],
  deploymentLabel: "Deployment — free tier now:",
  deploymentStack: ["Vercel", "Supabase · Postgres", "Render / Fly.io", "Free tier → paid, same stack"],
};

export const pipeline = {
  eyebrow: "15 / 20 · The Process Pipeline",
  headline: "Four phases, prototype in progress.",
  narrative: [
    "Concretely, here's how it's meant to run — four phases we're building as a prototype, some already working end-to-end, others still in progress, soon to be driven by configuration instead of hardcoded constants.",
  ],
  phases: [
    {
      num: "01",
      title: "Compile",
      subtitle: "Data Compiler",
      detail: "Messy files → one roster",
      expanded:
        "Regex-scans every messy Excel/CSV file teachers send in, extracts valid roll numbers, and compiles one clean master roster.",
    },
    {
      num: "02",
      title: "Pack",
      subtitle: "Matrix Generator",
      detail: "Capacity + anti-adjacency",
      expanded:
        "Greedy bin-packing places student groups into rooms under hard capacity and max-groups-per-room anti-malpractice constraints.",
    },
    {
      num: "03",
      title: "Seat",
      subtitle: "Bench Allocator",
      detail: "FIFO, column-first",
      expanded:
        "FIFO, column-first physical seat assignment — Left, Middle, Right — inside every room, branch by branch.",
    },
    {
      num: "04",
      title: "Render",
      subtitle: "Printable Maps",
      detail: "One clean chart, per room",
      expanded:
        "Generates a print-ready HTML seating chart per room, one classroom per A4 page, ready to download and print.",
    },
  ],
  dbNote:
    "Room + column + bench: one unique constraint. Double-booking becomes impossible, not just unlikely.",
};

export const techStackCurrent = {
  eyebrow: "12 / 20 · System Architecture",
  headline: "The stack actually running this pipeline today.",
  narrative: [
    "Not a future plan — this is the real stack our in-progress prototype is built on.",
  ],
  currentStackLabel: "Current prototype architecture — upload to printable chart:",
  currentStack: [
    { label: "Teacher", caption: "Uploads Excel/CSV student data" },
    { label: "Streamlit UI", caption: "Step-by-step web interface" },
    { label: "Pandas + Regex", caption: "Validates & organizes roster data" },
    { label: "Seat Engine", caption: "Python algorithm generates the arrangement" },
    {
      label: "Output",
      branches: [
        { label: "Excel (openpyxl)", caption: "Saves the seating plan" },
        { label: "HTML Report (base64)", caption: "Downloadable seating chart" },
      ],
    },
    { label: "Teacher", caption: "Downloads / prints the arrangement" },
  ],
};

export const techStackDataflow = {
  eyebrow: "13 / 20 · System Architecture",
  headline: "How a spreadsheet becomes a seating chart.",
  narrative: [
    "The same stack, traced end to end — six hops from a messy upload to a printable chart.",
  ],
  dataFlow: [
    "Teacher Excel/CSV uploads",
    "Pandas dataframe",
    "Regex-filtered roster",
    "Greedy-packed matrix (openpyxl export)",
    "FIFO-seated bench plan (openpyxl export)",
    "HTML seating chart (base64-encoded download)",
  ],
};

export const techStackFuture = {
  eyebrow: "14 / 20 · System Architecture",
  headline: "Where this is headed — the multi-tenant platform.",
  narrative: [
    "Same allocation logic, ported behind a proper multi-tenant web app once we move off Streamlit's single-session model.",
  ],
  architecture: [
    {
      layer: "Frontend",
      choice: "Next.js + Tailwind CSS",
      why: "Huge ecosystem — admin dashboards and public pages in one codebase.",
    },
    {
      layer: "Backend",
      choice: "Next.js API routes + Python engine",
      why: "Keeps the tested allocation logic in Python, called as a service.",
    },
    {
      layer: "Database",
      choice: "PostgreSQL (Supabase / Neon)",
      why: "Relational model fits Institution → Room → Exam → Student directly.",
    },
    {
      layer: "Auth",
      choice: "Supabase Auth / NextAuth.js",
      why: "Avoid hand-rolling auth; free at this scale.",
    },
    {
      layer: "Hosting",
      choice: "Vercel + Supabase + Render/Fly.io",
      why: "Free tiers now, upgrade path later with no re-architecture.",
    },
  ],
  futureStackNote: "Boring, proven, free-tier-friendly choices, not novelty for its own sake.",
};

export const demo = {
  eyebrow: "16 / 20 · Live Outputs & Demo",
  headline: "From a jumbled spreadsheet to a printable seating chart.",
  narrative: [
    "This is what the Data Compiler and Printable Maps phases actually turn one into the other.",
  ],
  beforeLabel: "Before — messy Excel/CSV input",
  beforeCaption: "No headers, no structure, one file per teacher.",
  beforeImage: "/images/demo/before.jpg",
  afterLabel: "After — printable seating chart",
  afterCaption: "One clean, print-ready A4 chart per room.",
  afterImage: "/images/demo/after.jpg",
  glassConceptLabel: "Concept — reimagining the interface",
  glassConceptCaption:
    "A glassmorphic take on the SeatWise hall dashboard. Mock data, not a live feature — click a filled or flagged seat to see it in action.",
};

export const impact = {
  eyebrow: "17 / 20 · Social Impact",
  headline: "The algorithm is the core. Free access is the point.",
  narrative: [
    "The allocation algorithm is the technical core. But the reason we think it's worth building at Kerala scale is what it does for institutions that today have no formal tooling at all.",
  ],
  cards: [
    {
      title: "Students",
      description: "Fewer risks, transparent record",
      detail: "Fewer malpractice opportunities and a transparent seat record that reduces disputes after the fact.",
      variant: "default" as const,
    },
    {
      title: "Exam-cell staff",
      description: "Hours saved, every cycle",
      detail: "Hours of manual compilation eliminated every cycle.",
      variant: "default" as const,
    },
    {
      title: "Under-resourced schools",
      description: "Free tier, real equity",
      detail:
        "A free tier gives a rural school with no dedicated exam controller the same rigor a large, well-resourced college already has.",
      variant: "positive" as const,
    },
    {
      title: "The state system",
      description: "Shared process, real audits",
      detail:
        "A shared, standardized process makes post-incident audits possible in a way ad hoc manual seating never has.",
      variant: "positive" as const,
    },
  ],
};

export const roadmap = {
  eyebrow: "18 / 20 · Future Plans & Roadmap",
  headline: "From KTU project to a free SaaS platform for every institution in Kerala.",
  narrative: [
    "The algorithm doesn't change from here — what changes is how many institutions can reach it, in three de-risked phases.",
  ],
  phases: [
    {
      badge: "A",
      title: "Academic MVP",
      timeframe: "This semester",
      detail:
        "The multi-tenant core, our own college fully live as tenant number one, and a second institution profile configured to prove the abstraction is real.",
    },
    {
      badge: "B",
      title: "Real Pilots",
      timeframe: "Next 2–6 months",
      detail: "Two to three institutions, ideally one school and one college, using it for an actual exam cycle.",
    },
    {
      badge: "C",
      title: "Free SaaS Platform",
      timeframe: "Registered company",
      detail:
        "A freemium, cloud-hosted SaaS: free for small institutions forever, paid tiers for larger colleges funding continued development.",
    },
  ],
  buildNote:
    "We built this using agentic AI pair-programming throughout our development workflow — several commits in this repository are co-authored by an AI coding agent, not just written with autocomplete.",
};

export const conclusion = {
  eyebrow: "19 / 20 · Conclusion",
  headline: "One platform. Every exam hall in Kerala. Starting with ours.",
  lede:
    "The core algorithm is already partly built and tested — not yet in production at our own college. We're proposing the discipline to make it belong to every institution that needs it.",
  narrative: [
    "What we're proposing isn't a leap of faith on the technology. It's the discipline to finish and generalize something we've already started building, so it belongs to every institution that needs it, not just the one it happened to be built for first.",
  ],
  links: [
    {
      label: "Prototype (in progress)",
      href: "https://github.com/muhammedrinshidvpr-coder/exam-seating-tkm",
      text: "github.com/muhammedrinshidvpr-coder/exam-seating-tkm",
    },
    {
      label: "Full plan",
      href: "https://github.com/muhammedrinshidvpr-coder/seatwise-kerala",
      text: "planning/ in this repository",
    },
  ],
};

export const qa = {
  eyebrow: "20 / 20 · Q/A",
  headline: "Thank you — happy to take questions.",
  promptChips: [
    { short: "Problem framing?", full: "Is Kerala-wide administrative burden the right scale, or should we narrow it?" },
    { short: "Scope realistic?", full: "Is the Core MVP list realistic for one semester with four students?" },
    { short: "Stack sanity-check", full: "A sanity check on the stack choice before we commit real weeks to it." },
    { short: "Pilot guidance", full: "What should a credible second-institution pilot look like for the report?" },
  ],
};

export const thankYou = {
  eyebrow: "Thank You",
  headline: "Thank you.",
  message:
    "Five of us, one exam-seating problem people have solved by hand for years. We're glad to walk through any part of it.",
  links: conclusion.links,
};
