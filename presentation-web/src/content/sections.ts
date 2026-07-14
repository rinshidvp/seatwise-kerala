export const opening = {
  eyebrow: "SeatWise Kerala · KTU Zeroth Presentation",
  headline: [
    "One exam hall, once, is easy.",
    "Every exam hall in Kerala, every cycle, is not.",
  ],
  lede:
    "Generalizing a seating-allocation tool already running a real college exam cell into a platform any school, polytechnic or university in Kerala can use.",
  narrative: [
    "We already have a working prototype — not a concept, but a tool in production today at our college, automating exam seating for a real exam cell.",
    "What we're proposing this semester is to take that single-college tool and generalize it into a platform that any school, polytechnic, or university in Kerala could configure and use.",
  ],
  meta: "10 sections · ~14 minutes · scroll to explore",
  deskCaption: "No two neighbours alike",
  team: [
    {
      num: "1",
      role: "Presentation Lead",
      name: "Narrative & Delivery",
      focus: "Opens & closes the review.",
    },
    {
      num: "2",
      role: "Research Lead",
      name: "Problem & Fieldwork",
      focus: "Problem framing, our survey.",
    },
    {
      num: "3",
      role: "Design Lead",
      name: "Prior Art & Solution",
      focus: "Literature, approach, architecture.",
    },
    {
      num: "4",
      role: "Roadmap Lead",
      name: "Impact & Scope",
      focus: "Social relevance, scope, the ask.",
    },
  ],
};

export const problem = {
  eyebrow: "01 / Ground Truth",
  headline:
    "Seating is the one exam-day task every institution still does entirely by hand.",
  narrative: [
    "There are over 150 engineering colleges in Kerala alone, and every one re-solves this same seating problem independently, every exam cycle.",
    "Add thousands of schools running SSLC and Plus Two board exams — with far less administrative staff than a college exam cell — and the same unmet need multiplies.",
    "Right now, essentially zero institutions keep a shared digital record of who sat where.",
  ],
  stats: [
    { value: 150, suffix: "+", label: "colleges. Same problem, alone." },
    { value: 1000, suffix: "s", label: "schools. Even less staff." },
    { value: 0, suffix: "", label: "shared digital seat records." },
  ],
  trio: [
    {
      title: "Time",
      description: "Hours lost, every cycle",
      detail:
        "Hours of manual roster compilation and re-typing, repeated per exam cell, per cycle, forever.",
      variant: "default" as const,
    },
    {
      title: "Risk",
      description: "Unmanaged adjacency",
      detail:
        "Unconstrained adjacency between classmates is the single easiest way to enable malpractice, handled ad hoc if at all.",
      variant: "risk" as const,
    },
    {
      title: "Accountability",
      description: "No record, no trace",
      detail:
        "With no digital seat record, there's no way to go back and investigate an incident after the fact.",
      variant: "default" as const,
    },
  ],
};

export const survey = {
  eyebrow: "02 / Ground Reality & Our Survey",
  headline:
    "Before we designed anything, we asked the people who deal with this firsthand.",
  narrative: [
    "We ran a short survey — six questions, aimed at both students and exam-cell staff, across school, polytechnic, and college institutions, not just our own department.",
    "Target: at least 40 to 60 responses across two or three institution types before the next review.",
  ],
  whoAsked: {
    title: "Who we asked",
    groups: ["Students", "Exam-cell staff", "3 institution types"],
    target: "40–60",
    targetLabel: "target responses before next review",
  },
  earlySignal: {
    title: "Fieldwork readiness",
    disclaimer: "Ready for live response collection",
    bars: [
      { label: "Questionnaire defined", value: 100 },
      { label: "Audience groups identified", value: 100 },
      { label: "Institution mix planned", value: 75 },
      { label: "Response collection pending", value: 25 },
    ],
  },
  questions: [
    {
      num: "01",
      short: "How decided?",
      full: "How is seating decided today?",
    },
    {
      num: "02",
      short: "Malpractice freq.",
      full: "How often have you witnessed or suspected adjacency-enabled malpractice?",
    },
    {
      num: "03",
      short: "Time spent",
      full: "How long does staff spend preparing a seating plan?",
    },
    {
      num: "04",
      short: "Any record?",
      full: "Is any record kept afterward?",
    },
    {
      num: "05",
      short: "Want a tool?",
      full: "Would a free shared tool be useful?",
    },
    {
      num: "06",
      short: "Open feedback",
      full: "What's most annoying about seating logistics today?",
    },
  ],
};

export const literature = {
  eyebrow: "03 / Literature Survey",
  headline:
    "This is a studied problem — just never studied as a shared platform.",
  narrative: [
    "A 2021 Springer paper treats exam seating as an NP-complete permutation problem solved with a genetic algorithm. A 2023 AJERD paper uses greedy graph-colouring over a course connection matrix. There are centralized packing algorithms, IEEE systems combining seating with invigilator duty allocation, and platforms like oPESA and SmartSeat — the closest prior art to what we're proposing.",
    "Zoom out further and exam timetabling — the broader academic field this sits inside — is a well-established constraint-satisfaction problem class, covered by decades of survey literature.",
  ],
  papers: [
    { num: "01", title: "Genetic optimizer", year: "Springer · 2021" },
    { num: "02", title: "Graph colouring", year: "AJERD · 2023" },
    { num: "03", title: "Centralized packing", year: "ResearchGate" },
    { num: "04", title: "Seat + duty allocation", year: "IEEE · 2018" },
    { num: "05", title: "oPESA / SmartSeat", year: "2018 – 2024" },
    { num: "06", title: "Timetabling surveys", year: "AI Review · 2024" },
    {
      num: "07",
      title: "SeatWise Kerala",
      year: "Multi-tenant platform",
      highlight: true,
    },
  ],
  callout:
    "Every prior approach optimizes seating for one fixed institution. None ask: what if any institution could configure itself into the same engine?",
  refs:
    "Springer '21 · AJERD '23 · IEEE '18 & '24 · oPESA · SmartSeat '24 · AI Review '24 — full citations in TEAM_ROLES.md",
};

export const approach = {
  eyebrow: "04 / Our Approach",
  headline:
    "We're not inventing a new algorithm. We're removing the assumption that there's only one institution.",
  narrative: [
    "We are not proposing a new allocation algorithm. We're proposing to remove the assumption, baked into every prior system and our own original prototype, that there's only ever one institution using it.",
  ],
  pairs: [
    {
      label: "Tenancy",
      before: "Single college, hardcoded",
      after: "Multi-tenant configuration",
    },
    {
      label: "Identity",
      before: "One fixed ID regex",
      after: "Per-institution ID pattern",
    },
    {
      label: "Room layout",
      before: "Fixed 45-seat hall",
      after: "Configurable per room",
    },
    {
      label: "Anti-malpractice",
      before: "Hardcoded max-3 rule",
      after: "Configurable constraint",
    },
    {
      label: "State",
      before: "Manual file hand-off",
      after: "Persistent database",
    },
  ],
  callout:
    "The packing algorithm never needed to know whether grouping meant branch, division, or class-section. Not a rewrite — a platform hiding inside an already-correct algorithm.",
};

export const architecture = {
  eyebrow: "05 / How It Works",
  headline: "Four phases, same as the prototype already running at our college.",
  narrative: [
    "Concretely, here's how it runs — four phases already running in production in our current prototype, now driven by configuration instead of constants.",
  ],
  phases: [
    {
      num: "01",
      title: "Compile",
      detail: "Messy files → one roster",
      expanded:
        "Takes messy roll-number files and produces one clean roster.",
    },
    {
      num: "02",
      title: "Pack",
      detail: "Capacity + anti-adjacency",
      expanded:
        "Greedy constraint packing — capacity and anti-adjacency rules enforced automatically.",
    },
    {
      num: "03",
      title: "Seat",
      detail: "FIFO, column-first",
      expanded: "FIFO, column-first bench assignment inside each room.",
    },
    {
      num: "04",
      title: "Render",
      detail: "Charts + digital record",
      expanded:
        "Produces print-ready charts plus a persistent digital record.",
    },
  ],
  demoCaption: "Simulated allocation, live",
  stackLabel: "Stack — boring, proven, free-tier:",
  stack: [
    "Next.js",
    "PostgreSQL · Supabase",
    "Python engine",
    "Row-Level Security",
    "Vercel",
  ],
  stackNote:
    "We picked this stack for being boring, proven, and free-tier friendly — not for novelty, because a KTU project and an early pilot both live or die on infrastructure cost.",
  dbNote:
    "Room + column + bench: one unique constraint. Double-booking becomes impossible, not just unlikely.",
};

export const impact = {
  eyebrow: "06 / Social Relevance",
  headline:
    "The algorithm is the core. Making it free for schools with no exam controller is the point.",
  narrative: [
    "The allocation algorithm is the technical core. But the reason we think it's worth building at Kerala scale is what it does for institutions that today have no formal tooling at all.",
  ],
  cards: [
    {
      title: "Students",
      description: "Fewer risks, transparent record",
      detail:
        "Fewer malpractice opportunities and a transparent seat record that reduces disputes after the fact.",
      variant: "default" as const,
    },
    {
      title: "Exam-cell staff",
      description: "Hours saved, every cycle",
      detail:
        "Hours of manual compilation eliminated every cycle.",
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
  eyebrow: "07 / Roadmap",
  headline:
    "We know exactly what we're building this semester — and what we're deliberately not.",
  narrative: [
    "We've deliberately split this into three phases, and we want to be upfront that we know exactly where the line is.",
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
      detail:
        "Two to three institutions, ideally one school and one college, using it for an actual exam cycle.",
    },
    {
      badge: "C",
      title: "Startup",
      timeframe: "Registered company",
      detail:
        "Once Phase B produces real, retained usage evidence — a registered company with paying or sponsored customers.",
    },
  ],
  deferredLabel: "Deferred on purpose, not forgotten",
  deferred: [
    { label: "Offline mode", reason: "Requires sync architecture — Phase B+" },
    { label: "ERP integration", reason: "Needs pilot data first — Phase B" },
    { label: "Native app", reason: "Web-first MVP covers exam cells — Phase C" },
    { label: "AI detection", reason: "Out of scope for seating allocation — Phase C" },
    { label: "Invigilator duty", reason: "Separate constraint problem — Phase B" },
    { label: "Notifications", reason: "Needs stable multi-tenant core — Phase B" },
  ],
};

export const teamAsk = {
  eyebrow: "08 / The Ask",
  headline: "This is a zeroth review — pressure-test the plan, not a demo.",
  narrative: [
    "This review is about validating the product plan before the full MVP build. The portfolio presentation is complete; the semester work is the multi-tenant product itself.",
  ],
  roles: [
    { member: "Presentation lead", owns: "Overall narrative; opens and closes." },
    { member: "Research lead", owns: "Problem framing and field research." },
    { member: "Design lead", owns: "Prior art and technical solution design." },
    { member: "Roadmap lead", owns: "Architecture, social impact, and scope." },
  ],
  asks: [
    {
      short: "Problem framing?",
      full: "Is Kerala-wide administrative burden the right scale, or should we narrow it?",
    },
    {
      short: "Scope realistic?",
      full: "Is the Core MVP list realistic for one semester with four students?",
    },
    {
      short: "Stack sanity-check",
      full: "A sanity check on the stack choice before we commit real weeks to it.",
    },
    {
      short: "Pilot guidance",
      full: "What should a credible second-institution pilot look like for the report?",
    },
  ],
};

export const closing = {
  eyebrow: "09 / Closing",
  headline: "One platform. Every exam hall in Kerala. Starting with ours.",
  lede:
    "The core algorithm already works — in production at our own college today. We're proposing the discipline to make it belong to every institution that needs it.",
  narrative: [
    "What we're proposing isn't a leap of faith on the technology. It's the discipline to make something that already works belong to every institution that needs it, not just the one it happened to be built for first.",
  ],
  links: [
    {
      label: "Prototype in production",
      href: "https://github.com/muhammedrinshidvpr-coder/exam-seating-tkm",
      text: "github.com/muhammedrinshidvpr-coder/exam-seating-tkm",
    },
    {
      label: "Full plan",
      href: "https://github.com/muhammedrinshidvpr-coder/seatwise-kerala",
      text: "planning/ in this repository",
    },
  ],
  thanks: "Thank you — happy to take questions.",
};
