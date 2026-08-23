# Assumptions Document: CareerCompass AI

**Project:** AI Career Counselor for Indian Working Professionals  
**Version:** 1.0  
**Date:** August 22, 2026  
**Author:** [Your Name]

---

## Document Purpose

This document outlines the key assumptions made during the design and development of CareerCompass AI. These assumptions are based on user research, secondary market analysis, and technical constraints. They represent our current understanding and may need validation or revision as we gather real user data.

---

## 1. Target Audience Assumptions

### 1.1 Demographics

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| Primary users are **24-30 years old** | Most professionals with 1-5 YOE fall in this age range | May miss older career switchers (30-35) |
| **80%+ are based in Tier-1 cities** (Bangalore, Mumbai, NCR, Hyderabad, Pune) | These cities have highest concentration of tech/corporate jobs | May not serve Tier-2 city professionals well |
| Users have **good English proficiency** | Required for tech/corporate roles, comfortable with English UI | Excludes vernacular language speakers |
| **60% male, 40% female** user split | Reflects gender distribution in Indian tech industry | Need to ensure product serves both equally |
| Users have **reliable internet access** (4G+) | Required for web app, AI chat features | May exclude users with poor connectivity |

**Validation Plan:** Track user demographics in first 100 signups

---

### 1.2 Professional Profile

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| Users are in **tech or tech-adjacent roles** (SDE, PM, Data Analyst, Designer, Business Analyst) | These roles dominate Indian corporate sector for young professionals | May not serve non-tech professionals (marketing, finance, HR) |
| Users work in **product companies, startups, or MNCs** | These organizations offer clearest career paths and salary growth | May not serve service company employees well (TCS, Infosys, Wipro) |
| **1-5 years of experience** is the sweet spot | Career decisions most critical in early career phase | May miss fresh grads (0 YOE) or mid-level (5-10 YOE) needs |
| Users earn **₹6-30 LPA** currently | Typical range for 1-5 YOE in tech roles | High earners (30+ LPA) may not need our service |
| Users are **individual contributors** (not managers yet) | Most professionals with 1-5 YOE haven't moved to management | May not serve early managers (team leads) |

**Validation Plan:** Survey first 50 users about role, company type, YOE, CTC

---

### 1.3 Behavioral Assumptions

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| Users are **actively considering career moves** in next 6-12 months | Career counseling most valuable when decision is imminent | May attract too many "just browsing" users |
| Users spend **1-2 hours/week** thinking about career decisions | Based on user research interviews | Overestimate → users won't engage deeply; Underestimate → product is too shallow |
| Users prefer **digital self-service** over phone/in-person counseling | Gen-Z/Millennial preference for on-demand digital tools | Some users may still want human interaction |
| Users will **spend 20-30 minutes** on initial assessment | Comprehensive assessment requires detailed input | Too long → drop-off; Too short → poor recommendations |
| Users will **return 2-3 times** in first month to refine roadmap | Career planning is iterative, not one-time | May be one-and-done usage pattern |

**Validation Plan:** Track user engagement metrics (time on site, return visits, chat usage)

---

## 2. Problem & Need Assumptions

### 2.1 Pain Points

| Assumption | Confidence | Supporting Evidence |
|------------|------------|---------------------|
| **Career decision anxiety** is universal among 1-5 YOE professionals | High | 100% of user interviews expressed anxiety |
| Users **lack personalized guidance** and rely on unreliable sources (friends, Reddit) | High | 85% of interviewees used peer advice as primary source |
| **Generic Western advice** doesn't translate to Indian context | High | 100% of interviewees wanted India-specific advice |
| Users **can't afford traditional career coaches** (₹10-20k for 3-5 sessions) | Medium | Only 1/7 interviewees had used paid coach |
| Users feel **overwhelmed by options** and suffer from decision paralysis | High | Common theme in user interviews and Reddit analysis |

**Validation Plan:** Ask users "What problem were you trying to solve?" in post-signup survey

---

### 2.2 Unmet Needs

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| Users need **India-specific salary benchmarks** in LPA (not USD) | Salary is #1 career factor; Indian data is scarce | Users may not care as much about salary data |
| Users want **actionable steps** (not generic advice like "follow your passion") | Frustrated with platitudes, want concrete next actions | May prefer inspirational/motivational content |
| Users need **skill gap analysis** to know what to learn | Upskilling is critical but users don't know what's valuable | Users may already know what skills to learn |
| Users want **career path comparison** (3-4 options with pros/cons) | Don't want single "best" answer, want informed choice | Users may want definitive "do this" recommendation |
| Users need **MBA ROI clarity** specific to their situation | MBA is expensive (₹20-40L) and decision is agonizing | MBA decision may be emotional, not data-driven |

**Validation Plan:** Feature usage analytics + user feedback surveys

---

## 3. Solution Assumptions

### 3.1 Product Capabilities

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| **AI (Claude) can provide quality career guidance** comparable to human coaches | LLMs are good at reasoning, personalization, empathy | AI may hallucinate, give generic advice, or lack nuance |
| **10-question assessment** is sufficient to generate personalized roadmap | Balance between depth and user effort | Too shallow → poor recommendations; Too deep → user drop-off |
| **Text-based chat interface** is preferred over voice/video | Easier to implement, users can refer back to advice | Some users may prefer voice interaction |
| **Response time of 5-10 seconds** is acceptable for AI-generated advice | Users understand AI needs time to think | Users may expect instant responses |
| **Freemium model** (free basic, paid premium) will drive adoption | Users want to try before buying; free tier attracts users | Users may not upgrade to paid if free tier is too good |

**Validation Plan:** User satisfaction scores (NPS), feature request tracking

---

### 3.2 User Trust & Adoption

| Assumption | Confidence | Supporting Evidence |
|------------|------------|---------------------|
| Users will **trust AI-generated career advice** if it's specific and cites data | Medium | 71% of interviewees open to AI with conditions |
| Users will **share personal career data** (CTC, role, goals) for personalized advice | High | Users already share this on Reddit/Blind anonymously |
| Users will **engage with AI chatbot** for follow-up questions | Medium | Chatbots are mainstream now (ChatGPT, customer service) |
| Users will **act on AI recommendations** (e.g., learn a skill, apply for jobs) | Medium | Depends on quality of advice and user motivation |
| Users will **recommend product to peers** if it solves their problem | High | Career advice is frequently sought from friends |

**Validation Plan:** Track referral rate, testimonials, social media mentions

---

### 3.3 Competitive Positioning

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| **No direct competitor** offers AI + India-specific career counseling | Researched market, no exact match found | Hidden competitors may exist or emerge quickly |
| **India-specific data** is our key differentiator | Generic tools (ChatGPT, LinkedIn) lack local context | Competitors can copy India data within months |
| **Speed to market** matters more than perfect features | MVP validates idea; iterate based on real user feedback | Rushed product may have poor UX or buggy AI |
| Users will tolerate **some AI mistakes** if we're transparent and improve | Early adopters are forgiving if product is useful | Poor AI output could kill trust permanently |
| **Traditional career coaches** are not direct competitors (different price point, audience) | Coaches serve executives/senior folks, we serve early career | Coaches may expand to our segment |

**Validation Plan:** Competitive analysis refresh every quarter

---

## 4. Technical Assumptions

### 4.1 Infrastructure & Performance

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| **AWS Bedrock (Claude API)** will remain available and affordable | AWS is reliable, Bedrock is production-grade | API could be deprecated or pricing could increase |
| **PostgreSQL** can handle 10,000+ users on free/cheap tier | SQL is scalable, we're not storing massive data per user | May need to upgrade DB sooner than expected |
| **Vercel + Railway** free tiers are sufficient for prototype/early traction | Free tiers support moderate traffic | May hit limits quickly if product goes viral |
| **Response time < 10 seconds** for AI roadmap generation | Claude API is fast, we optimize prompts | Complex queries may take 20-30 seconds |
| **99% uptime** is achievable with managed services (Vercel, Railway, AWS) | These platforms are highly reliable | Third-party dependencies can fail |

**Validation Plan:** Monitor API latency, error rates, uptime

---

### 4.2 Data & AI Quality

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| **Hardcoded India salary data** (2026) will be accurate enough for 6-12 months | Salaries don't change drastically quarter-to-quarter | Rapid market changes (recession, boom) could make data stale |
| **Claude Sonnet 4** provides sufficient quality for career advice | State-of-art LLM, good reasoning and empathy | May need to upgrade to Claude Opus for better quality |
| **Prompt engineering** is sufficient; no fine-tuning needed for MVP | Good prompts + few-shot examples = quality output | May need fine-tuning on India-specific career data |
| **No PII (Personally Identifiable Information)** needs to be stored for MVP | Users okay with anonymous usage, no login required | Users may want to save their roadmaps (needs login) |
| **AI hallucinations** can be mitigated with structured output + citations | We use JSON schema + instruct AI to cite sources | Hallucinations could harm user trust |

**Validation Plan:** Manual review of 100 AI-generated roadmaps, user feedback on accuracy

---

## 5. Business Model Assumptions

### 5.1 Monetization

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| **Freemium model** (free basic, ₹999-1999/mo premium) will work | 57% of interviewees willing to pay ₹500-2000/mo | Users may not see enough value in premium |
| **Free tier** includes: 1 assessment, 1 roadmap, 10 chat messages | Enough to showcase value, not enough to fully solve problem | Free tier too generous → no upgrades; Too limited → no adoption |
| **Premium tier** includes: unlimited assessments, unlimited chat, resume review, mentor matching | Power users will pay for depth and ongoing support | Users may only need one-time advice |
| **Target conversion rate:** 5-10% free → paid | Typical SaaS freemium conversion rate | Career advice may be one-time need → lower conversion |
| **Lifetime value (LTV)** of paid user: ₹12-24k (6-12 months retention) | Users stay subscribed while actively job searching | Users may churn after achieving career goal |

**Validation Plan:** Track free → paid conversion, churn rate, revenue per user

---

### 5.2 Growth & Traction

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| **Word-of-mouth** will be primary growth driver | Career advice is shared among peers frequently | May need paid marketing sooner than expected |
| **Target:** 100 users in first month, 500 in 3 months, 2000 in 6 months | Conservative growth estimates for niche product | Could be slower (unproven) or faster (viral) |
| **Reddit, LinkedIn, Twitter** are best channels for organic marketing | Where target users hang out and discuss careers | May need to explore communities like Grapevine, Blind India |
| **College partnerships** (IITs, tier-1 colleges) can drive adoption | Students graduating into 1 YOE are prime users | Colleges may not allow external tools |
| **No paid marketing budget** needed for first 6 months (bootstrap mode) | MVP can validate product-market fit organically | Organic growth may be too slow to reach critical mass |

**Validation Plan:** Track user acquisition channels, CAC (if paid), viral coefficient

---

## 6. Market Assumptions

### 6.1 Market Size

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| **TAM (Total Addressable Market):** ~10M working professionals in India with 1-5 YOE in tech/corporate roles | Based on NASSCOM data, LinkedIn India profiles | Overestimate if many are unemployed or in non-target roles |
| **SAM (Serviceable Available Market):** ~2M in Tier-1 cities, tech-forward, English-speaking | Subset of TAM that matches our product fit | Still too broad; need to validate who actually needs career counseling |
| **SOM (Serviceable Obtainable Market):** 20-50k users in Year 1 (0.2-0.5% of SAM) | Realistic for bootstrap startup with no marketing budget | May be too optimistic for unproven product |
| **Market growth:** Indian tech workforce growing 10-15% YoY | India is talent hub, tech sector expanding | Recession or slowdown could stall growth |

**Validation Plan:** Compare with publicly traded competitors (if any), industry reports

---

### 6.2 Competitive Landscape

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| **Direct competitors are weak or non-existent** | No AI + India-specific career tool found in research | Hidden competitors or pivots from adjacent players |
| **Indirect competitors** (ChatGPT, LinkedIn Learning, career coaches) serve different needs | ChatGPT is generic; LinkedIn is content, not counseling; coaches are expensive | Users may be satisfied enough with alternatives |
| **Barriers to entry are low** (anyone can build AI tool) | LLMs are commoditized, no deep moat | Fast-followers can copy within 3-6 months |
| **Our moat is:** speed (first mover), India data depth, user trust | Build brand and user base before competition arrives | Moat may not be defensible long-term |

**Validation Plan:** Quarterly competitive analysis, user surveys on alternatives considered

---

## 7. Regulatory & Compliance Assumptions

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| **No special licensing** required to provide career advice in India | Career counseling is not regulated like financial/medical advice | May need certification or compliance |
| **Data privacy laws** (DPDP Act 2023) are manageable with standard practices | We don't store PII unnecessarily, use encryption, get consent | Non-compliance could lead to fines or shutdown |
| **AI liability** is user's responsibility (we provide guidance, not guarantees) | Disclaimer: "AI is advisory, not definitive" | Users may sue if AI advice leads to bad outcome |
| **No copyright issues** with career data (salary ranges, company info) | Data is publicly available or aggregated | Some data sources may have usage restrictions |

**Validation Plan:** Legal review before scaling, add Terms of Service + Privacy Policy

---

## 8. User Behavior Assumptions

### 8.1 Engagement Patterns

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| Users will **complete 10-question assessment** in one sitting | 20-30 min is acceptable for important decision | Users may drop off midway |
| Users will **read full roadmap** (5-10 min) after generation | They invested time in assessment, want full output | Users may skim or abandon |
| Users will **use chat 3-5 times** to clarify doubts | Follow-up questions are natural after complex advice | Users may not engage with chat at all |
| Users will **return 2-3 times in first month** to update inputs or explore new paths | Career planning is iterative | One-and-done usage pattern |
| Users will **share roadmap with friends/colleagues** for feedback | Career decisions are often discussed with peers | Users may keep roadmap private |

**Validation Plan:** Track completion rates, time on page, return visits, share actions

---

### 8.2 Decision-Making

| Assumption | Rationale | Risk if Wrong |
|------------|-----------|---------------|
| Users will **act on AI recommendations** within 1-3 months | Roadmap spurs action (learn skill, apply for jobs) | Users may read advice but not act |
| Users **trust data-driven advice** more than anecdotal advice | Gen-Z/Millennials are data-savvy | Some users prefer stories/testimonials |
| Users want **multiple career path options** (not single recommendation) | Don't want to feel boxed in, want informed choice | Users may prefer clear "best" answer |
| Users will **upgrade to paid if free tier solves 50% of problem** | Paid tier unlocks remaining 50% value | Free tier may be sufficient for most users |

**Validation Plan:** User surveys, interviews with power users

---

## 9. Risks & Mitigation Strategies

### High-Risk Assumptions (Require Immediate Validation)

| Assumption | Risk | Mitigation |
|------------|------|------------|
| AI can provide quality career advice | AI may hallucinate or give generic advice | Manual review of 100 outputs, iterative prompt improvement |
| Users will trust AI guidance | Lack of trust → no adoption | Show transparent reasoning, cite sources, offer human escalation |
| Freemium model will work | Users don't upgrade → no revenue | A/B test pricing, upsell premium features |
| India-specific data is accurate | Wrong data → bad advice → user churn | Cross-check with multiple sources (Glassdoor, AmbitionBox, Naukri) |
| Users will complete long assessment | High drop-off → low conversion | Shorten assessment or make it progressive (save & resume) |

---

### Medium-Risk Assumptions (Monitor Closely)

| Assumption | Risk | Mitigation |
|------------|------|------------|
| Word-of-mouth is sufficient for growth | Slow adoption | Invest in content marketing (SEO, blogs, Reddit posts) |
| 1-5 YOE is right segment | Too narrow → small market | Expand to fresh grads (0 YOE) or mid-level (5-10 YOE) later |
| Text chat is preferred interface | Users want voice/video | Add voice input option in V2 |
| Users are in Tier-1 cities | Miss Tier-2/3 audience | Expand salary data to smaller cities |

---

### Low-Risk Assumptions (Revisit in 6 Months)

| Assumption | Risk | Mitigation |
|------------|------|------------|
| English-only UI is fine | Excludes vernacular users | Add Hindi/regional languages in V3 |
| Web app is sufficient | Users want mobile app | Build mobile app if demand is clear |
| No regulatory issues | Sudden regulation | Monitor DPDP Act compliance, add disclaimers |

---

## 10. Success Criteria & Validation Metrics

To validate assumptions, we will track:

| Metric | Target (Month 1) | Target (Month 3) | Target (Month 6) |
|--------|------------------|------------------|------------------|
| **Total Users** | 100 | 500 | 2,000 |
| **Assessment Completion Rate** | 60% | 70% | 75% |
| **Chat Engagement Rate** | 40% | 50% | 60% |
| **Return Visit Rate (within 30 days)** | 30% | 40% | 50% |
| **Free → Paid Conversion** | 2% | 5% | 10% |
| **NPS (Net Promoter Score)** | 30+ | 40+ | 50+ |
| **AI Accuracy Score** (manual review) | 70% | 80% | 85% |

---

## 11. Learning Agenda

Key questions to answer in first 3 months:

1. **Do users trust AI career advice?** → Track NPS, qualitative feedback
2. **Is India-specific data valuable?** → A/B test generic vs India-specific advice
3. **What's the right price point?** → Survey users, test ₹499, ₹999, ₹1999 tiers
4. **How often do users return?** → Track DAU/MAU ratio
5. **What features drive upgrades?** → Analyze premium conversion funnels
6. **Who are our actual users?** → Survey demographics vs assumptions
7. **What's the primary acquisition channel?** → Track referral sources
8. **Do users act on advice?** → Follow-up surveys: "Did you take action?"

---

## 12. Assumption Changelog

| Date | Assumption Changed | Old | New | Reason |
|------|-------------------|-----|-----|--------|
| Aug 22, 2026 | Initial assumptions documented | N/A | See above | Based on user research + market analysis |
| [Future] | TBD | TBD | TBD | Will update as we gather real data |

---

## Conclusion

This document captures our **current best guesses** about the market, users, and product. Many assumptions are **medium to high risk** and require validation through real user data.

**Next steps:**
1. Launch MVP and track validation metrics
2. Update assumptions monthly based on learnings
3. Pivot product strategy if key assumptions prove false

---

**Document Owner:** [Your Name]  
**Last Updated:** August 22, 2026  
**Next Review:** September 22, 2026 (monthly cadence)
