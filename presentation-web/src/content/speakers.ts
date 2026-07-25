import type { SlideId } from "@/content/navigation";

export const speakers = [
  {
    id: "s1",
    name: "Muhammed Rinshid V P",
    role: "Team Lead & Product Vision",
    initials: "MR",
    focus: "Opens, closes, and shares the product vision.",
    photoSrc: "/images/team/s1.jpg",
  },
  {
    id: "s2",
    name: "Rahandeep",
    role: "Research & Problem Analysis Lead",
    initials: "RD",
    focus: "Ground reality, problem framing, objectives, SDG.",
    photoSrc: "/images/team/s2.jpg",
  },
  {
    id: "s3",
    name: "Nirmal",
    role: "Business Strategy & Deployment Lead",
    initials: "NM",
    focus: "Feasibility and business/deployment strategy.",
    photoSrc: "/images/team/s3.jpg",
  },
  {
    id: "s4",
    name: "Athil",
    role: "Technical Architecture Lead",
    initials: "AT",
    focus: "System architecture and technical stack.",
    photoSrc: "/images/team/s4.jpg",
  },
  {
    id: "s5",
    name: "Mohammed Nafih",
    role: "Solution & Algorithm Lead",
    initials: "MN",
    focus: "The process pipeline and live demo.",
    photoSrc: "/images/team/s5.jpg",
  },
] as const;

export type SpeakerId = (typeof speakers)[number]["id"];

type SlideMeta = {
  speaker: SpeakerId;
  handoff?: string;
};

export const slideMeta: Record<SlideId, SlideMeta> = {
  title: { speaker: "s1" },
  team: { speaker: "s1" },
  introduction: { speaker: "s1", handoff: "Passing to Rahandeep for Ground Reality & Research." },
  motivation: { speaker: "s2" },
  problem: { speaker: "s2" },
  objectives: { speaker: "s2" },
  sdg: { speaker: "s2", handoff: "Passing to Nirmal for Feasibility & Business Strategy." },
  "feasibility-overview": { speaker: "s3" },
  "feasibility-comparison": { speaker: "s3" },
  "feasibility-deployment": { speaker: "s3", handoff: "Passing to Athil for System Architecture." },
  "techstack-current": { speaker: "s4" },
  "techstack-dataflow": { speaker: "s4" },
  "techstack-future": { speaker: "s4", handoff: "Passing to Nafih for the Process Pipeline." },
  pipeline: { speaker: "s5" },
  demo: { speaker: "s5", handoff: "Passing to Rinshid for Future Vision & Conclusion." },
  future: { speaker: "s1" },
  conclusion: { speaker: "s1" },
};

export function getSpeaker(id: SpeakerId) {
  return speakers.find((speaker) => speaker.id === id)!;
}
