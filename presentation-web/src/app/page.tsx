import { DeckNavProvider } from "@/components/providers/DeckNavProvider";
import { ScrollProgress } from "@/components/layout/ScrollProgress";
import { SectionNav } from "@/components/layout/SectionNav";
import { SiteHeader } from "@/components/layout/SiteHeader";
import { SlideNavButtons } from "@/components/layout/SlideNavButtons";
import { ConclusionSlide } from "@/components/slides/ConclusionSlide";
import { FeasibilityComparisonSlide } from "@/components/slides/FeasibilityComparisonSlide";
import { FeasibilityDeploymentSlide } from "@/components/slides/FeasibilityDeploymentSlide";
import { FeasibilityOverviewSlide } from "@/components/slides/FeasibilityOverviewSlide";
import { FutureImpactSlide } from "@/components/slides/FutureImpactSlide";
import { IntroductionSlide } from "@/components/slides/IntroductionSlide";
import { LiveDemoSlide } from "@/components/slides/LiveDemoSlide";
import { MotivationSlide } from "@/components/slides/MotivationSlide";
import { ObjectivesSlide } from "@/components/slides/ObjectivesSlide";
import { PipelineSlide } from "@/components/slides/PipelineSlide";
import { ProblemSlide } from "@/components/slides/ProblemSlide";
import { SDGSlide } from "@/components/slides/SDGSlide";
import { TeamSlide } from "@/components/slides/TeamSlide";
import { TechStackCurrentSlide } from "@/components/slides/TechStackCurrentSlide";
import { TechStackDataflowSlide } from "@/components/slides/TechStackDataflowSlide";
import { TechStackFutureSlide } from "@/components/slides/TechStackFutureSlide";
import { TitleSlide } from "@/components/slides/TitleSlide";

export default function Home() {
  return (
    <DeckNavProvider>
      <ScrollProgress />
      <SiteHeader />
      <SectionNav />
      <SlideNavButtons />
      <main>
        <TitleSlide />
        <TeamSlide />
        <IntroductionSlide />
        <MotivationSlide />
        <ProblemSlide />
        <ObjectivesSlide />
        <SDGSlide />
        <FeasibilityOverviewSlide />
        <FeasibilityComparisonSlide />
        <FeasibilityDeploymentSlide />
        <TechStackCurrentSlide />
        <TechStackDataflowSlide />
        <TechStackFutureSlide />
        <PipelineSlide />
        <LiveDemoSlide />
        <FutureImpactSlide />
        <ConclusionSlide />
      </main>
    </DeckNavProvider>
  );
}
