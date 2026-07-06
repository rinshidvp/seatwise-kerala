# Startup Development Path

> Part of the [Master Plan](00_overview.md). Cross-ref: [Social Relevance](01_social_relevance.md), [Feature Roadmap](03_feature_roadmap.md).

## 1. Phased Roadmap

```
Phase A — KTU Academic Project (this semester)
  - Multi-tenant MVP (see 04_technical_architecture.md)
  - Own college as fully live tenant #1
  - Second institution profile configured (school or college), lightly piloted if time allows
  - Report + demo submitted

Phase B — Real Pilots (next 2-6 months post-submission)
  - 2-3 real institutions using it for an actual exam cycle
  - Ideally mix one school + one college, to prove the "any institution" claim with evidence
  - Collect structured feedback: time saved, errors caught, feature gaps

Phase C — Registered Startup (once pilots show real retained usage)
  - Formal company registration
  - Paying customers or institutional sponsorship
  - Apply to incubation/funding programs (see §4)
```

Do not skip to Phase C before Phase B produces real evidence — a KTU project with a working
academic pilot is a strong foundation; a startup pitch with no real users is not.

## 2. Business Model — Recommendation

**Recommended model: freemium per-institution SaaS subscription, tiered by institution size.**

- **Free tier:** small institutions (single-section schools, small polytechnics) — a limited
  number of exams/students per year, core allocation + printable charts only. This directly
  serves the equity argument in [01_social_relevance.md](01_social_relevance.md) (under-resourced
  institutions get real value at zero cost) and builds a large, low-friction user base for
  word-of-mouth referral between institutions.
- **Paid tier:** larger colleges/universities — unlimited exams, V2 features (invigilator
  allocation, analytics dashboard, malpractice logging, notifications), priced per exam cycle or
  per student-seat, not a flat SaaS seat license (institutions don't have "seats" in the SaaS
  sense — usage is cyclical, so price around actual exam-cycle usage).

Why this over the alternatives: pure one-time licensing gives no recurring revenue and no
incentive to keep improving the product; a university-wide KTU-mandated deal is attractive
long-term but requires institutional relationships you don't have yet — freemium lets you prove
value bottom-up (individual exam cells adopting it directly) before attempting any top-down deal.

## 3. Go-to-Market Strategy (Kerala-Specific)

1. **First pilots via your own network:** your college's exam cell (already a live user),
   your IEDC/college innovation cell, and personal faculty contacts at 1-2 other colleges.
2. **School outreach:** a single well-connected school (e.g. through a teacher contact or your
   own former school) is enough for a credible "works for schools too" pilot — don't attempt a
   broad school sales push before the product is proven at one school.
3. **Leverage the KTU project itself as a sales artifact:** a working, evaluated academic
   project with a real report is a stronger credibility signal to a skeptical exam controller
   than a cold pitch — lead with "this is already in use at [your college]," not "please try my
   idea."
4. **Word of mouth between exam controllers:** exam cell staff across Kerala colleges know each
   other through KTU-wide coordination meetings and inter-college moderation — a good experience
   at one college is a realistic referral path to the next, more so than generic marketing.

## 4. Ecosystem Programs to Plug Into

| Program | What it typically offers | What it typically requires |
|---|---|---|
| College IEDC (Innovation & Entrepreneurship Development Cell) | Mentorship, small seed funds, campus visibility, help with early pilots | Usually just being a registered student at the college; low barrier — start here first |
| Kerala Startup Mission (KSUM) | Seed grants, incubation space, investor connects, student innovator programs | A registered idea/team, sometimes a working prototype — your MVP will qualify once built |
| KTU Innovation/Incubation Cell | University-level recognition, possible academic credit alignment, incubator access | Usually a KTU-affiliated student/alumni status and a working project — your KTU submission itself is the qualifying artifact |
| Kerala Education Department programs (longer-term) | Potential for state-level pilot/endorsement | Track record from Phase B pilots — not realistic before real usage evidence exists |

Start with IEDC (lowest barrier, immediate), treat KSUM as the Phase C target once you have
pilot evidence, and don't chase state-level programs until Phase B is genuinely proven.

## 5. Key Domain Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Student data privacy, especially for minors in schools | Store only the minimum needed (ID + name + grouping, not broader student records); clear data-retention policy; no third-party data sharing; consider this a hard requirement, not an afterthought, before any school pilot. |
| Resistance to changing an established manual workflow | Design the upload/export UX to mirror what exam cells already do (file upload, printable chart) rather than demanding a new mental model — this is already true of the current tool's design and should be preserved. |
| Seasonal/cyclical usage (exams cluster a few times a year) | Pricing and infrastructure choices (§2, [04](04_technical_architecture.md)) are already chosen with this in mind — avoid any model that assumes steady daily usage. |
| Variance in digital literacy across rural vs. urban institutions | Prioritize simplicity over feature count in the free tier; treat onboarding friction as a churn risk equal in importance to any missing feature. |
| Solo-founder bandwidth | Keep Phase A/B scope disciplined per [03_feature_roadmap.md](03_feature_roadmap.md) — do not add V2/long-term features before Phase B pilots demand them. |
