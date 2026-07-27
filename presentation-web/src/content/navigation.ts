export const navigation = [
  { id: "title", label: "Title" },
  { id: "team", label: "Meet the Team" },
  { id: "introduction", label: "Introduction" },
  { id: "motivation", label: "Motivation & Survey" },
  { id: "survey-evidence", label: "Survey Evidence" },
  { id: "problem", label: "Problem Statement" },
  { id: "objectives", label: "Objectives" },
  { id: "sdg", label: "SDG" },
  { id: "feasibility-overview", label: "Feasibility — Overview" },
  { id: "feasibility-comparison", label: "Feasibility — Comparison" },
  { id: "feasibility-deployment", label: "Feasibility — Deployment" },
  { id: "techstack-current", label: "Architecture — Stack" },
  { id: "techstack-dataflow", label: "Architecture — Data Flow" },
  { id: "techstack-future", label: "Architecture — Future Platform" },
  { id: "pipeline", label: "Process Pipeline" },
  { id: "demo", label: "Live Demo" },
  { id: "impact", label: "Social Impact" },
  { id: "future", label: "Future Plans & Roadmap" },
  { id: "conclusion", label: "Conclusion & Q/A" },
  { id: "thankyou", label: "Thank You" },
] as const;

export type SlideId = (typeof navigation)[number]["id"];
