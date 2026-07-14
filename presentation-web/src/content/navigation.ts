export const navigation = [
  { id: "opening", label: "Opening" },
  { id: "problem", label: "Problem" },
  { id: "survey", label: "Ground Reality" },
  { id: "literature", label: "Literature" },
  { id: "approach", label: "Our Approach" },
  { id: "architecture", label: "How It Works" },
  { id: "impact", label: "Impact" },
  { id: "roadmap", label: "Roadmap" },
  { id: "team-ask", label: "Team & Ask" },
  { id: "closing", label: "Closing" },
] as const;

export type SectionId = (typeof navigation)[number]["id"];
