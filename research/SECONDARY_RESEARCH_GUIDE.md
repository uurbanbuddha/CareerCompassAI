# 📊 SECONDARY RESEARCH GUIDE - CareerCompass AI

## Research Objectives

1. Understand Indian job market trends (1-5 YOE segment)
2. Gather salary benchmarks by role/industry/location
3. Identify common career transition patterns
4. Analyze skill demand and gaps
5. Validate market opportunity

---

## DATA SOURCES & HOW TO USE THEM

### **1. Naukri JobSpeak Reports**

**URL:** https://www.naukri.com/jobspeak

**What to extract:**
- Hiring trends by industry
- In-demand skills
- Salary growth rates
- Geographic demand (Bangalore, Mumbai, NCR, Pune, Hyderabad)

**Key metrics:**
- % growth in job postings YoY
- Top 10 in-demand skills
- Average salary by experience band

**How to use:**
```bash
# Manual download or screenshot key charts
# Focus on: Tech, Product, Consulting, Marketing roles
```

---

### **2. AmbitionBox Salary Data**

**URL:** https://www.ambitionbox.com/salaries

**What to extract:**
- Company-wise salary ranges
- Role-wise compensation (1-5 YOE)
- Comparison: Startup vs. MNC vs. Product companies

**Roles to research:**
- Software Engineer (1-5 YOE)
- Product Manager (2-5 YOE)
- Data Analyst (1-4 YOE)
- Business Analyst (1-4 YOE)
- Marketing Manager (3-5 YOE)

**Data format:**
| Role | 1 YOE | 2 YOE | 3 YOE | 4 YOE | 5 YOE |
|------|-------|-------|-------|-------|-------|
| SWE  | 6L    | 10L   | 15L   | 20L   | 25L   |

---

### **3. LinkedIn Talent Insights (Free Alternative: LinkedIn Posts)**

**Method:** Search LinkedIn for:
- "salary survey India 2024"
- "career transition stories"
- "1 year experience advice"

**What to extract:**
- Real career switch stories
- Salary negotiation tips
- Common career paths (e.g., Engineer → PM)

**Hashtags to follow:**
- #IndianTech
- #CareerAdviceIndia
- #SalaryInIndia
- #TechCareers

---

### **4. Reddit Research**

**Subreddits:**
- r/developersIndia (500K+ members)
- r/Indian_Academia
- r/IndianWorkplace
- r/careeradvice

**Search queries:**
- "should I switch company"
- "MBA vs upskilling"
- "2 years experience what next"
- "career transition advice"

**What to extract:**
- Common questions (FAQ analysis)
- Pain points (complaints, frustrations)
- Success stories (what worked)

**Method:**
```bash
# Use Reddit search:
# site:reddit.com "2 years experience" "career advice" India
```

---

### **5. Glassdoor India**

**URL:** https://www.glassdoor.co.in/

**What to extract:**
- Company reviews (culture, growth)
- Interview experiences
- Salary reports (verify against AmbitionBox)

**Focus companies:**
- Top startups: Razorpay, Zerodha, CRED, Swiggy, Zomato
- Product cos: Google, Microsoft, Amazon, Flipkart
- Consulting: McKinsey, BCG, Deloitte

---

### **6. Government Data (NASSCOM, AICTE)**

**NASSCOM Strategic Review:**
- Tech industry employment trends
- Skill gap analysis
- Future demand projections

**AICTE Reports:**
- Engineering graduate employment rates
- Preferred sectors
- Starting salaries

**URL:** https://www.nasscom.in/knowledge-center

---

### **7. Quora - Career Questions**

**Search:** 
- "MBA worth it India 2024"
- "software engineer career path India"
- "product management without MBA"

**What to extract:**
- Common misconceptions
- Detailed career roadmaps from experienced folks
- ROI calculations (MBA, certifications)

---

### **8. YouTube Career Channels (India-specific)**

**Channels to analyze:**
- Varun Mayya (startup/career advice)
- Tanay Pratap (tech careers)
- Raj Shamani (business/entrepreneurship)

**What to extract:**
- Most viewed videos (indicates pain points)
- Comment section (real questions people ask)
- Advice patterns (what's commonly recommended)

---

### **9. Job Posting Analysis (Web Scraping)**

**Sites to scrape:**
- Naukri.com
- LinkedIn Jobs
- AngelList (startup jobs)
- Wellfound (tech startups)

**Data to collect:**
```python
{
  "role": "Software Engineer",
  "experience_required": "2-4 years",
  "skills": ["Python", "React", "AWS"],
  "salary_range": "10-18 LPA",
  "location": "Bangalore",
  "company_size": "50-200",
  "posted_date": "2024-01-15"
}
```

**Analysis:**
- Top 20 in-demand skills
- Average salary by skill
- Geographic clustering
- Skill combination patterns

**Script:** See `scripts/job_scraper.py`

---

## RESEARCH FRAMEWORK

### **STEP 1: Market Sizing**

**Calculate:**
- Total working professionals in India (1-5 YOE): ~15-20M
- Target segment (tech/product/consulting): ~3-5M
- Digital-savvy, English-speaking: ~2-3M
- Willing to use AI tools: ~500K-1M

**TAM/SAM/SOM:**
- TAM (Total): ₹5,000 Cr (5M users × ₹10K/year)
- SAM (Serviceable): ₹500 Cr (500K users × ₹10K/year)
- SOM (Obtainable): ₹5 Cr (5K users × ₹10K/year in Year 1)

---

### **STEP 2: Persona Development**

**Create 3 personas based on research:**

**Persona 1: The Switcher (2 YOE)**
- Name: Rahul, 24, Software Engineer
- Location: Bangalore
- Problem: "Should I switch for 40% hike or stay for learning?"
- Goals: Maximize salary without compromising growth
- Fears: Making wrong choice, FOMO

**Persona 2: The Confused (3.5 YOE)**
- Name: Priya, 26, Business Analyst
- Location: Mumbai
- Problem: "MBA vs. Product Management certification?"
- Goals: Pivot to high-paying, high-growth role
- Fears: Opportunity cost, ROI of education

**Persona 3: The Plateaued (4.5 YOE)**
- Name: Arjun, 27, Product Manager
- Location: NCR
- Problem: "Management track vs. IC track? International move?"
- Goals: Clear 5-year vision, avoid stagnation
- Fears: Wrong specialization, age pressure (30)

---

### **STEP 3: Competitive Analysis**

**Competitors:**

| Product | Target | Price | Strengths | Weaknesses |
|---------|--------|-------|-----------|------------|
| **LinkedIn Career** | Global | Free | Large data | Generic, Western-focused |
| **Naukri FastForward** | India | ₹999-2999 | Job matching | Not counseling-focused |
| **Mentro/Topmate** | India | ₹500-5000/session | Human mentors | Expensive, not scalable |
| **ChatGPT (generic)** | Global | $20/mo | Powerful AI | Not India-specific |

**Our Differentiation:**
- India-specific data (salaries, companies, pathways)
- Structured career assessment + roadmap
- Ongoing support (not one-time)
- Affordable (₹499-999/month vs. ₹5K/session)

---

### **STEP 4: Key Insights to Validate**

**Hypotheses to test:**

1. **H1:** Professionals with 2-4 YOE face maximum career confusion
   - **Validation:** Interview responses, Reddit post frequency

2. **H2:** Salary is #1 decision factor, but "growth" is closely tied
   - **Validation:** Survey responses, job switch reasons

3. **H3:** People don't trust generic career advice; want India-specific data
   - **Validation:** "Would you use AI counselor?" response

4. **H4:** Willingness to pay ₹500-1000/month for AI counseling
   - **Validation:** Pricing question in interviews

5. **H5:** Top 3 pain points: Lack of data, no trusted mentor, decision paralysis
   - **Validation:** Open-ended interview questions

---

## DATA COMPILATION

### **Create these documents:**

**1. Salary Benchmarking Sheet**
- Excel/Google Sheets with 100+ data points
- Roles: SWE, PM, Analyst, Marketing, Consulting
- Experience: 1-5 YOE
- Cities: Top 6 metros
- Companies: Startup/Product/Service/MNC

**2. Career Paths Database**
- 20-30 common career trajectories
- Example: "Engineer (1 YOE) → Senior Engineer (3 YOE) → Tech Lead (5 YOE)"
- Include: Skills needed, salary growth, timeline

**3. Skill Demand Analysis**
- Top 50 in-demand skills
- Growth trends (increasing/stable/declining)
- Average salary premium per skill

**4. MBA ROI Calculator**
- Costs: IIM (₹25L), ISB (₹40L), Tier-2 (₹15L)
- Post-MBA salary: ₹20-50L
- Break-even timeline: 2-5 years
- Alternatives: PM certifications (₹50K-2L)

---

## RESEARCH OUTPUT

### **Deliverable: Market Research Report (PDF)**

**Sections:**

1. **Executive Summary** (1 page)
   - Key findings
   - Market opportunity
   - Solution validation

2. **Market Analysis** (3 pages)
   - Target audience size
   - Pain points
   - Current solutions & gaps

3. **Salary & Career Data** (5 pages)
   - Benchmarking tables
   - Career path diagrams
   - Skill demand charts

4. **User Insights** (3 pages)
   - Interview summary
   - Persona profiles
   - Feature prioritization

5. **Competitive Landscape** (2 pages)
   - Competitor matrix
   - Differentiation strategy

6. **Appendix** (5 pages)
   - Raw data tables
   - Interview transcripts (anonymized)
   - Sources & methodology

---

## TIMELINE

**Day 1:**
- Gather Naukri, AmbitionBox data
- Scrape 100+ job postings
- Analyze Reddit/Quora threads

**Day 2:**
- Conduct 3-4 interviews
- Compile salary benchmarking sheet
- Create persona profiles

**Day 3:**
- Conduct remaining interviews
- Finalize career paths database
- Write market research report

---

## NEXT STEPS

1. **Start with job scraping** (easiest to automate)
2. **Schedule interviews** (reach out today)
3. **Compile salary data** (use template in `/research/salary_data.xlsx`)

**Ready to start? Run the job scraper script:**
```bash
cd ~/CareerCompassAI/scripts
python job_scraper.py
```

---

**GOAL: By Day 3, have 100+ data points and 5+ interview insights to inform product design.**
