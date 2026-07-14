import { ScrollProgress } from "@/components/layout/ScrollProgress";
import { SectionNav } from "@/components/layout/SectionNav";
import { SiteHeader } from "@/components/layout/SiteHeader";
import { ApproachSection } from "@/components/sections/ApproachSection";
import { ArchitectureSection } from "@/components/sections/ArchitectureSection";
import { ClosingSection } from "@/components/sections/ClosingSection";
import { ImpactSection } from "@/components/sections/ImpactSection";
import { LiteratureSection } from "@/components/sections/LiteratureSection";
import { OpeningSection } from "@/components/sections/OpeningSection";
import { ProblemSection } from "@/components/sections/ProblemSection";
import { RoadmapSection } from "@/components/sections/RoadmapSection";
import { SurveySection } from "@/components/sections/SurveySection";
import { TeamAskSection } from "@/components/sections/TeamAskSection";

export default function Home() {
  return (
    <>
      <ScrollProgress />
      <SiteHeader />
      <SectionNav />
      <main>
        <OpeningSection />
        <ProblemSection />
        <SurveySection />
        <LiteratureSection />
        <ApproachSection />
        <ArchitectureSection />
        <ImpactSection />
        <RoadmapSection />
        <TeamAskSection />
        <ClosingSection />
      </main>
    </>
  );
}
