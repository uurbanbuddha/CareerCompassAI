# CareerCompass AI - Scope Document

**Project:** AI Career Counselor for Indian Working Professionals  
**Target Audience:** Professionals with 1-5 years of work experience  
**Date:** [Current Date]  
**Version:** 1.0

---

## 1. PROBLEM STATEMENT

### 1.1 The Challenge
Indian professionals with 1-5 years of experience face critical career decisions with limited access to personalized, data-driven guidance:

- **Lack of Trusted Advisors:** Most don't have mentors or coaches
- **Information Overload:** Too many options, no clear direction
- **Decision Paralysis:** Fear of making wrong career moves
- **Limited Market Data:** Don't know realistic salary ranges or growth paths
- **Generic Advice:** Western-centric content doesn't apply to Indian market

### 1.2 Current Solutions & Their Gaps

| Solution | Limitation |
|----------|------------|
| LinkedIn Career | Generic, Western-focused, not actionable |
| Human Coaches | Expensive (₹5K-50K/session), not scalable |
| Friends/Family | Biased, not data-driven |
| Job Boards | Transactional, no counseling |

### 1.3 Opportunity
- **Market Size:** 15-20M working professionals (1-5 YOE) in India
- **Target Segment:** 2-3M digital-savvy, English-speaking professionals
- **Willingness to Pay:** ₹500-1000/month for career guidance (validated in interviews)

---

## 2. SOLUTION OVERVIEW

### 2.1 Product Description
**CareerCompass AI** is an AI-powered career counseling platform that provides:
1. **Personalized Career Assessment** (10 questions)
2. **AI-Generated Career Roadmaps** (3 tailored paths)
3. **Ongoing Chat Support** (24/7 AI counselor)
4. **India-Specific Data** (Salaries, companies, market trends)

### 2.2 Key Differentiators
- ✅ **India-Specific:** Salary data from Bangalore to tier-2 cities
- ✅ **Data-Driven:** Real market insights, not generic advice
- ✅ **Actionable:** Next steps, not just philosophy
- ✅ **Accessible:** Free assessment + ₹999/mo vs. ₹5K/session coaches
- ✅ **Always Available:** Chat anytime, instant responses

---

## 3. TARGET AUDIENCE

### 3.1 Primary Persona: "The Switcher" (2 YOE)
- **Demographics:** 24-26 years old, tier-1 city, ₹8-15 LPA
- **Current Role:** Software Engineer, Product Analyst, Consultant
- **Pain Point:** "Should I switch for 40% hike or stay for learning?"
- **Goals:** Maximize salary without compromising long-term growth
- **Behavior:** Active on LinkedIn, reads r/IndianWorkplace, watches career YouTube

### 3.2 Secondary Persona: "The Confused" (3.5 YOE)
- **Demographics:** 26-28 years old, considering MBA/pivot
- **Current Role:** Mid-level IC (engineer, analyst, marketing)
- **Pain Point:** "MBA vs. certifications vs. on-job learning?"
- **Goals:** Clear 5-year vision, avoid wasting time/money
- **Behavior:** Researches extensively, seeks validation from multiple sources

### 3.3 Tertiary Persona: "The Plateaued" (4.5 YOE)
- **Demographics:** 27-29 years old, hitting growth ceiling
- **Current Role:** Senior IC deciding manager vs. specialist track
- **Pain Point:** "What's my next big move?"
- **Goals:** Avoid stagnation, position for 10-year success
- **Behavior:** Less active job seeker, more strategic planner

---

## 4. IN SCOPE (MVP Features)

### 4.1 Core Features (Must-Have)
1. **Career Assessment**
   - 10-question survey
   - Captures: Role, experience, location, goals, concerns
   - Time: 10 minutes

2. **AI-Generated Roadmap**
   - Powered by Claude AI
   - Output:
     - Current state analysis
     - 3 career path options (with pros/cons)
     - Recommended skills (prioritized)
     - Next steps (30 days)
     - 6-month milestones
     - Potential challenges
     - Resources (courses, books, communities)

3. **Chat with AI Counselor**
   - Follow-up questions
   - Salary negotiation tips
   - Company-specific advice
   - Role transition guidance

4. **India-Specific Data**
   - Salary benchmarks (5 cities × 10 roles × 5 YOE levels)
   - Career paths for: SWE, PM, Analyst, Consultant, Marketing
   - Top 50 in-demand skills

### 4.2 User Flow
```
Landing Page
    ↓
Assessment (10 questions)
    ↓
AI Processing (Claude)
    ↓
Roadmap Display (3 paths + skills + steps)
    ↓
Chat Interface (ongoing support)
```

---

## 5. OUT OF SCOPE (Future Phases)

### 5.1 Not Included in MVP
- ❌ User accounts / authentication
- ❌ Progress tracking over time
- ❌ Mentor matching with humans
- ❌ Job board integration
- ❌ Course recommendations marketplace
- ❌ Mobile apps (iOS/Android)
- ❌ Resume review
- ❌ Interview prep
- ❌ Personality assessments
- ❌ Peer community features

### 5.2 Why Not Now?
**Focus on Core Value:** Validate that AI-generated roadmaps solve the problem before adding complexity.

**Phased Approach:**
- Phase 1 (MVP): Assessment + Roadmap + Chat
- Phase 2: User accounts, save/revisit roadmaps
- Phase 3: Progress tracking, before/after analysis
- Phase 4: Human mentor matching
- Phase 5: Mobile apps, community

---

## 6. SUCCESS METRICS

### 6.1 Product Validation (First 30 Days)
- **Target:** 100 assessments completed
- **Conversion:** 60%+ complete full assessment
- **Satisfaction:** 4+ stars average rating
- **Chat Engagement:** 30%+ users ask follow-up questions

### 6.2 Business Validation (First 90 Days)
- **Users:** 500 unique assessments
- **Engagement:** 20%+ return to chat within 7 days
- **Referral:** 15%+ organic word-of-mouth growth
- **Paid Conversion:** 5%+ willing to pay ₹999/mo (if premium launched)

### 6.3 Quality Metrics
- **Roadmap Relevance:** 80%+ users rate as "helpful" or "very helpful"
- **AI Accuracy:** <5% responses require human intervention
- **Technical:** <2s API response time, 99.5% uptime

---

## 7. TECHNICAL ARCHITECTURE

### 7.1 Stack
**Backend:**
- FastAPI (Python)
- PostgreSQL (Database)
- Claude AI (Anthropic)
- Railway (Hosting)

**Frontend:**
- React + Vite
- Tailwind CSS
- Vercel (Hosting)

**Why This Stack?**
- Fast development (ship in 6-7 days)
- Scalable (handle 10K users easily)
- Cost-effective (< ₹5K/month for 1000 users)
- Best AI (Claude > GPT for nuanced career advice)

### 7.2 Data Sources
- **Salary Data:** AmbitionBox, Glassdoor, Naukri (manual compilation)
- **Career Paths:** Curated from 20+ interviews + public data
- **Skills Demand:** Job posting analysis (scraped 1000+ postings)

---

## 8. ASSUMPTIONS (See ASSUMPTIONS.md for full list)

### 8.1 Key Assumptions
1. Users have stable internet and can access web app
2. English proficiency is sufficient for interaction
3. Users are willing to spend 10 minutes on assessment
4. Claude AI remains accessible and affordable
5. Manual data (salaries, paths) is accurate enough for MVP

---

## 9. RISKS & MITIGATIONS

| Risk | Impact | Mitigation |
|------|--------|------------|
| AI gives bad advice | High | Fallback logic, human review of samples |
| Low user adoption | High | Strong user research, iterate on feedback |
| Salary data becomes stale | Medium | Quarterly updates, crowdsource from users |
| Claude API costs too much | Medium | Cache responses, optimize prompts |
| Competitors copy quickly | Low | Build brand, network effects, data moat |

---

## 10. TIMELINE & MILESTONES

### MVP Development (7 Days)
- **Day 1-2:** User research (5-7 interviews)
- **Day 3-4:** Backend + AI integration
- **Day 5-6:** Frontend + integration
- **Day 7:** Deploy + documentation

### Post-Launch (30 Days)
- **Week 1:** Get 50 users, collect feedback
- **Week 2-3:** Iterate on roadmap quality
- **Week 4:** Prepare for scale (100+ users)

---

## 11. OPEN QUESTIONS

1. Should MVP include user accounts or be anonymous?
   - **Decision:** Anonymous for MVP (faster, lower friction)

2. Free forever or freemium model?
   - **Decision:** Free MVP, test pricing post-validation

3. How detailed should career paths be?
   - **Decision:** 3 paths with 4-5 roles each, enough to be actionable

---

**Prepared for:** Leap Finance Assignment  
**Contact:** [Your Name]  
**Last Updated:** [Date]
