# 🚀 COMPLETE BUILD GUIDE - CareerCompass AI

**Full-stack AI Career Counselor for Leap Finance Assignment**

---

## 📁 PROJECT STRUCTURE

```
CareerCompassAI/
├── backend/               # FastAPI + PostgreSQL + Claude AI
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py       # FastAPI app entry
│   │   ├── database.py   # Database connection
│   │   ├── models.py     # SQLAlchemy models
│   │   ├── schemas.py    # Pydantic schemas
│   │   ├── crud.py       # Database operations
│   │   ├── ai_counselor.py  # Claude AI integration
│   │   ├── career_data.py   # India-specific career paths
│   │   └── config.py     # Settings
│   ├── requirements.txt
│   ├── .env
│   └── README.md
├── frontend/              # React + Tailwind
│   ├── src/
│   │   ├── components/
│   │   │   ├── Hero.jsx
│   │   │   ├── Assessment.jsx
│   │   │   ├── Chat.jsx
│   │   │   └── Roadmap.jsx
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
├── research/
│   ├── USER_INTERVIEW_SCRIPT.md
│   ├── SECONDARY_RESEARCH_GUIDE.md
│   ├── interview_notes/
│   └── market_data/
├── documentation/
│   ├── SCOPE_DOCUMENT.md
│   ├── ASSUMPTIONS.md
│   ├── USER_RESEARCH_SUMMARY.md
│   └── TECHNICAL_ARCHITECTURE.md
└── scripts/
    ├── job_scraper.py
    ├── deploy_backend.sh
    └── deploy_frontend.sh
```

---

## ⚙️ SETUP INSTRUCTIONS

### **STEP 1: Prerequisites**

```bash
# Install required software
brew install python@3.11    # or python3.11
brew install postgresql@15
brew install node@20

# Verify installations
python3.11 --version  # Should be 3.11+
node --version        # Should be 20+
psql --version        # Should be 15+
```

### **STEP 2: Database Setup**

```bash
# Start PostgreSQL
brew services start postgresql@15

# Create database
createdb careercompass

# Verify
psql careercompass
# Type \q to exit
```

### **STEP 3: Backend Setup**

```bash
cd ~/CareerCompassAI/backend

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY

# Run database migrations
alembic upgrade head

# Start backend
uvicorn app.main:app --reload --port 8000
```

**Backend will run at:** http://localhost:8000  
**API docs:** http://localhost:8000/docs

### **STEP 4: Frontend Setup**

```bash
cd ~/CareerCompassAI/frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

**Frontend will run at:** http://localhost:5173

---

## 🎯 IMPLEMENTATION TIMELINE (6-7 DAYS)

### **DAY 1-2: RESEARCH & DATA**
- [ ] Conduct 5-7 user interviews
- [ ] Scrape 100+ job postings
- [ ] Compile salary data (20 roles × 5 YOE levels)
- [ ] Create 3 user personas
- [ ] Document 20 career paths

**Deliverable:** Research document with insights

### **DAY 3: BACKEND FOUNDATION**
- [ ] Set up FastAPI project structure
- [ ] Create database models (User, Assessment, Chat, Roadmap)
- [ ] Implement Claude AI integration
- [ ] Build career data module (paths, salaries, skills)
- [ ] Create REST API endpoints

**Deliverable:** Working API with /docs

### **DAY 4: AI COUNSELOR LOGIC**
- [ ] Write Claude prompts for career counseling
- [ ] Implement assessment scoring algorithm
- [ ] Create career path recommendation engine
- [ ] Build chat interface logic
- [ ] Add roadmap generation

**Deliverable:** AI that gives personalized advice

### **DAY 5: FRONTEND BUILD**
- [ ] Create React app with Vite
- [ ] Build landing page (hero + features)
- [ ] Create assessment form (10 questions)
- [ ] Implement chat interface
- [ ] Build roadmap display component

**Deliverable:** Complete UI connected to backend

### **DAY 6: INTEGRATION & POLISH**
- [ ] Connect frontend to backend APIs
- [ ] Add loading states and error handling
- [ ] Implement responsive design
- [ ] Add animations (Framer Motion)
- [ ] Test full user journey

**Deliverable:** Working end-to-end prototype

### **DAY 7: DOCUMENTATION & DEPLOYMENT**
- [ ] Write scope document
- [ ] Compile user research summary
- [ ] Create technical architecture doc
- [ ] Deploy backend to Railway
- [ ] Deploy frontend to Vercel
- [ ] Record demo video

**Deliverable:** Deployed app + complete documentation

---

## 🔑 KEY FEATURES TO BUILD

### **1. Career Assessment (10 Questions)**

```javascript
const questions = [
  {
    id: 1,
    question: "What is your current role?",
    type: "select",
    options: ["Software Engineer", "Product Manager", "Data Analyst", 
              "Business Analyst", "Marketing", "Consulting", "Other"]
  },
  {
    id: 2,
    question: "How many years of work experience do you have?",
    type: "select",
    options: ["0-1 years", "1-2 years", "2-3 years", "3-4 years", 
              "4-5 years", "5+ years"]
  },
  {
    id: 3,
    question: "What is your primary career goal?",
    type: "multiselect",
    options: ["Higher salary", "Learn new skills", "Work-life balance",
              "Switch industries", "Leadership role", "Start my own thing"]
  },
  {
    id: 4,
    question: "What's your biggest career concern right now?",
    type: "textarea"
  },
  {
    id: 5,
    question: "Which city are you based in?",
    type: "select",
    options: ["Bangalore", "Mumbai", "NCR (Delhi/Gurgaon/Noida)", 
              "Pune", "Hyderabad", "Chennai", "Other"]
  },
  {
    id: 6,
    question: "What is your current annual CTC? (Optional)",
    type: "select",
    options: ["0-5 LPA", "5-10 LPA", "10-15 LPA", "15-20 LPA", 
              "20-30 LPA", "30+ LPA", "Prefer not to say"]
  },
  {
    id: 7,
    question: "Are you considering an MBA or specialized certification?",
    type: "radio",
    options: ["Yes, actively planning", "Maybe, exploring options", 
              "No, prefer on-the-job learning", "Already completed"]
  },
  {
    id: 8,
    question: "How satisfied are you with your current role?",
    type: "slider",
    min: 1,
    max: 10
  },
  {
    id: 9,
    question: "What skills do you want to develop? (Select up to 3)",
    type: "multiselect",
    max: 3,
    options: ["Technical skills", "Leadership", "Communication",
              "Data analysis", "Product management", "Sales", "Design"]
  },
  {
    id: 10,
    question: "If you could ask a career expert one question, what would it be?",
    type: "textarea"
  }
];
```

### **2. AI Counselor Prompts (Claude Integration)**

```python
# app/ai_counselor.py

import anthropic
from typing import Dict, List

class AICounselor:
    def __init__(self, api_key: str):
        self.client = anthropic.Anthropic(api_key=api_key)
    
    def generate_career_roadmap(self, assessment_data: Dict) -> Dict:
        """Generate personalized career roadmap based on assessment"""
        
        prompt = f"""
You are an expert career counselor specializing in Indian professionals with 1-5 years of experience.

Based on this professional's assessment:
- Current Role: {assessment_data['current_role']}
- Experience: {assessment_data['years_of_experience']}
- Location: {assessment_data['location']}
- Current CTC: {assessment_data['current_ctc']}
- Career Goals: {', '.join(assessment_data['career_goals'])}
- Biggest Concern: {assessment_data['biggest_concern']}
- Satisfaction Level: {assessment_data['satisfaction']}/10

Generate a detailed career roadmap with:

1. **Current State Analysis** (2-3 sentences about their current position)
2. **3 Recommended Career Paths** (with specific roles, timelines, and salary expectations)
3. **Skills to Develop** (prioritized list with rationale)
4. **Immediate Next Steps** (3-5 actionable items for next 30 days)
5. **6-Month Milestones** (concrete goals)
6. **Potential Challenges** (what to watch out for)
7. **Resources** (courses, books, communities relevant to Indian market)

Use Indian context: IIT/IIM pathways, startup ecosystem, MNC vs startup tradeoffs, tier-1 vs tier-2 city considerations.

Format response as JSON with this structure:
{{
  "current_analysis": "...",
  "career_paths": [
    {{
      "title": "Path 1 Name",
      "description": "...",
      "timeline": "...",
      "salary_trajectory": "...",
      "pros": [...],
      "cons": [...]
    }}
  ],
  "skills": [
    {{
      "skill": "Skill name",
      "priority": "High/Medium/Low",
      "why": "...",
      "how": "..."
    }}
  ],
  "next_steps": [...],
  "six_month_goals": [...],
  "challenges": [...],
  "resources": [...]
}}
"""
        
        message = self.client.messages.create(
            model="claude-sonnet-4",
            max_tokens=4000,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return parse_json_response(message.content[0].text)
    
    def chat_response(self, user_message: str, context: Dict) -> str:
        """Handle ongoing career counseling chat"""
        
        system_prompt = f"""
You are an AI career counselor specialized in Indian professionals (1-5 YOE).

User context:
- Role: {context.get('current_role')}
- Experience: {context.get('years_of_experience')}
- Location: {context.get('location')}

Provide specific, actionable advice grounded in Indian job market reality.
Reference real companies, realistic salary ranges, and India-specific considerations.
Be empathetic but direct. Keep responses concise (3-4 paragraphs).
"""
        
        message = self.client.messages.create(
            model="claude-sonnet-4",
            max_tokens=1000,
            system=system_prompt,
            messages=[{"role": "user", "content": user_message}]
        )
        
        return message.content[0].text
```

### **3. Career Data Module (India-Specific)**

```python
# app/career_data.py

CAREER_PATHS = {
    "software_engineer": [
        {
            "path_name": "Individual Contributor (IC) Track",
            "roles": [
                {"title": "SDE-1", "yoe": "0-2", "salary": "6-15 LPA"},
                {"title": "SDE-2", "yoe": "2-4", "salary": "15-30 LPA"},
                {"title": "SDE-3/Senior", "yoe": "4-6", "salary": "30-50 LPA"},
                {"title": "Staff Engineer", "yoe": "6-8", "salary": "50-80 LPA"}
            ],
            "skills": ["DSA", "System Design", "Cloud (AWS/GCP)", 
                      "Distributed Systems", "Leadership"],
            "companies": ["Google", "Microsoft", "Amazon", "Flipkart", 
                         "Razorpay", "Zerodha"]
        },
        {
            "path_name": "Management Track",
            "roles": [
                {"title": "SDE-2", "yoe": "2-3", "salary": "15-25 LPA"},
                {"title": "Tech Lead", "yoe": "3-5", "salary": "25-45 LPA"},
                {"title": "Engineering Manager", "yoe": "5-7", "salary": "45-70 LPA"},
                {"title": "Senior EM", "yoe": "7-10", "salary": "70-120 LPA"}
            ],
            "skills": ["Technical expertise", "People management", 
                      "Project planning", "Stakeholder management"],
            "companies": ["Product companies", "Startups scaling up"]
        },
        {
            "path_name": "Pivot to Product Management",
            "roles": [
                {"title": "APM/Associate PM", "yoe": "2-3", "salary": "15-25 LPA"},
                {"title": "PM", "yoe": "3-5", "salary": "25-50 LPA"},
                {"title": "Senior PM", "yoe": "5-7", "salary": "50-80 LPA"}
            ],
            "skills": ["Product sense", "User research", "SQL/Analytics",
                      "Communication", "Business acumen"],
            "transition_advice": "Build side projects, take PM courses (Reforge, Product School), network with PMs",
            "companies": ["CRED", "Razorpay", "Swiggy", "Zomato"]
        }
    ],
    "product_manager": [...],
    "data_analyst": [...],
    # Add 10-15 more roles
}

SALARY_DATA = {
    "bangalore": {
        "software_engineer": {
            "1_yoe": {"min": 6, "median": 10, "max": 18},
            "2_yoe": {"min": 10, "median": 15, "max": 25},
            "3_yoe": {"min": 15, "median": 20, "max": 35},
            "4_yoe": {"min": 20, "median": 28, "max": 50},
            "5_yoe": {"min": 25, "median": 35, "max": 70}
        }
    },
    # Add data for Mumbai, NCR, Pune, Hyderabad
}

SKILLS_DEMAND = {
    "high_demand": [
        {"skill": "React", "demand_score": 95, "avg_salary_premium": "15%"},
        {"skill": "Python", "demand_score": 92, "avg_salary_premium": "12%"},
        {"skill": "AWS", "demand_score": 90, "avg_salary_premium": "18%"},
        # Top 50 skills
    ]
}

def get_career_paths(role: str, yoe: int) -> List[Dict]:
    """Return relevant career paths based on current role and experience"""
    pass

def get_salary_benchmark(role: str, yoe: int, location: str) -> Dict:
    """Return salary range for given parameters"""
    pass

def recommend_skills(current_skills: List[str], target_role: str) -> List[Dict]:
    """Return skills to learn for career transition"""
    pass
```

---

## 📊 API ENDPOINTS

### **Backend API Structure:**

```
POST   /api/assessment        # Submit career assessment
GET    /api/roadmap/{user_id} # Get personalized roadmap
POST   /api/chat              # Chat with AI counselor
GET    /api/salary-data       # Get salary benchmarks
GET    /api/career-paths      # Get career path options
POST   /api/users             # Create/update user
GET    /api/health            # Health check
```

---

## 🎨 FRONTEND COMPONENTS

### **Key React Components:**

1. **Hero.jsx** - Landing page with value prop
2. **Assessment.jsx** - 10-question form
3. **Chat.jsx** - AI counselor chat interface
4. **Roadmap.jsx** - Visual career roadmap display
5. **SalaryChart.jsx** - Salary benchmarking visualization
6. **PathCard.jsx** - Career path option cards

---

## 🚀 DEPLOYMENT

### **Backend (Railway):**

```bash
# Install Railway CLI
npm install -g railway

# Login
railway login

# Create project
railway init

# Add PostgreSQL
railway add postgresql

# Deploy
railway up
```

### **Frontend (Vercel):**

```bash
# Install Vercel CLI
npm install -g vercel

# Deploy
cd frontend
vercel
```

---

## 📄 DOCUMENTATION TO WRITE

### **1. Scope Document (5 pages)**
- Problem statement
- Target audience analysis
- Solution overview
- Key features
- Out of scope
- Success metrics

### **2. Assumptions Document (2 pages)**
- Technical assumptions
- User behavior assumptions
- Market assumptions
- Data availability assumptions

### **3. User Research Summary (8-10 pages)**
- Interview methodology
- Key findings (pain points, needs)
- User personas (3 detailed profiles)
- Feature prioritization
- Pricing insights
- Competitive analysis

### **4. Technical Architecture (3 pages)**
- System diagram
- Tech stack rationale
- Database schema
- API design
- Scalability considerations

---

## 🎥 DEMO VIDEO SCRIPT

**Duration: 5 minutes**

1. **Intro (30s):** Problem statement, target audience
2. **Landing Page (30s):** Show value prop, start assessment
3. **Assessment (1min):** Walk through 10 questions
4. **Roadmap (2min):** Show AI-generated career paths, explain logic
5. **Chat (1min):** Demo conversation with AI counselor
6. **Conclusion (30s):** Recap features, next steps

---

## ✅ FINAL CHECKLIST

**Before Submission:**

- [ ] Working prototype deployed and accessible via URL
- [ ] 5-7 user interviews conducted and documented
- [ ] Scope document written (includes all assumptions)
- [ ] User research summary completed
- [ ] Technical architecture documented
- [ ] Demo video recorded
- [ ] README with setup instructions
- [ ] Code commented and clean
- [ ] Test with 3+ people outside your circle
- [ ] Email sent to asha.jayaram@leapfinance.com

---

## 💡 PRO TIPS

1. **Start with research first** - Don't code until you have 5+ interviews
2. **Use real data** - Scrape actual job postings, don't make up salary numbers
3. **Keep it simple** - Better to have 3 features working perfectly than 10 half-done
4. **Document as you go** - Don't leave docs for last day
5. **Test with real users** - Get feedback from 1-5 YOE professionals
6. **Show your work** - Leap values process as much as outcome

---

**NEXT: Start building! I'll create all the code files you need.**

Ready to proceed? Let me know which part you want me to build first:
- A) Backend (FastAPI + AI integration)
- B) Frontend (React components)
- C) Research materials (interview templates)
- D) Documentation (scope doc template)
- E) All of the above (complete package)
