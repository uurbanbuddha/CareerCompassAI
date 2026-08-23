"""
India-specific career data, salary benchmarks, and market insights
This data should be updated regularly based on actual market research
"""

from typing import Dict, List

# CAREER PATHS DATABASE
CAREER_PATHS = {
    "Software Engineer": {
        "paths": [
            {
                "name": "Individual Contributor (IC) Track",
                "roles": [
                    {"title": "SDE-1 / Software Engineer", "yoe": "0-2", "salary_range": "6-15 LPA"},
                    {"title": "SDE-2 / Senior Software Engineer", "yoe": "2-4", "salary_range": "15-30 LPA"},
                    {"title": "SDE-3 / Staff Engineer", "yoe": "4-7", "salary_range": "30-60 LPA"},
                    {"title": "Principal Engineer", "yoe": "7-10", "salary_range": "60-100+ LPA"}
                ],
                "key_skills": ["DSA", "System Design", "Cloud (AWS/Azure/GCP)", "Distributed Systems"],
                "best_for": "Deep technical expertise, love for coding, less interest in people management",
                "companies": ["Google", "Microsoft", "Amazon", "Flipkart", "Razorpay", "Zerodha", "CRED"]
            },
            {
                "name": "Engineering Manager Track",
                "roles": [
                    {"title": "SDE-2", "yoe": "2-3", "salary_range": "15-25 LPA"},
                    {"title": "Tech Lead", "yoe": "3-5", "salary_range": "25-45 LPA"},
                    {"title": "Engineering Manager", "yoe": "5-8", "salary_range": "45-80 LPA"},
                    {"title": "Senior EM / Director", "yoe": "8-12", "salary_range": "80-150 LPA"}
                ],
                "key_skills": ["Technical Leadership", "People Management", "Project Planning", "Communication"],
                "best_for": "Interest in mentoring, building teams, strategic thinking",
                "companies": ["Startups scaling up", "Product companies", "Big Tech"]
            },
            {
                "name": "Pivot to Product Management",
                "roles": [
                    {"title": "Associate PM / APM", "yoe": "2-3 (after transition)", "salary_range": "18-30 LPA"},
                    {"title": "Product Manager", "yoe": "4-6", "salary_range": "30-55 LPA"},
                    {"title": "Senior PM", "yoe": "6-9", "salary_range": "55-90 LPA"}
                ],
                "key_skills": ["Product Sense", "User Research", "SQL/Data Analysis", "Communication", "Business Acumen"],
                "transition_tips": "Build side projects, take PM courses (Reforge, Product School), network with PMs, leverage technical background",
                "best_for": "Interested in business + tech intersection, user-focused, strategic thinkers",
                "companies": ["CRED", "Razorpay", "Swiggy", "Zomato", "Ola", "PhonePe"]
            }
        ]
    },
    "Product Manager": {
        "paths": [
            {
                "name": "Senior PM → Group PM → VP Product",
                "roles": [
                    {"title": "Product Manager", "yoe": "2-4", "salary_range": "25-45 LPA"},
                    {"title": "Senior PM", "yoe": "4-6", "salary_range": "45-70 LPA"},
                    {"title": "Group PM / Lead PM", "yoe": "6-9", "salary_range": "70-110 LPA"},
                    {"title": "VP Product / CPO", "yoe": "9-15", "salary_range": "110-200+ LPA"}
                ],
                "key_skills": ["Product Strategy", "Data-Driven Decision Making", "Leadership", "Stakeholder Management"],
                "best_for": "Deep PM career, building product orgs, strategic roles",
                "companies": ["Flipkart", "PhonePe", "Paytm", "Product-led startups"]
            },
            {
                "name": "PM → Founder / Entrepreneur",
                "roles": [
                    {"title": "Senior PM", "yoe": "4-6", "salary_range": "45-70 LPA"},
                    {"title": "Solopreneur / Co-founder", "yoe": "Variable", "salary_range": "0-XX CR (high variance)"}
                ],
                "key_skills": ["0-to-1 Product Building", "Fundraising", "Team Building", "Sales", "Grit"],
                "transition_tips": "Start side projects, build MVP, understand fundraising, network in startup ecosystem",
                "best_for": "High risk tolerance, want ownership, entrepreneurial mindset",
                "companies": ["Own startup", "Early-stage co-founding"]
            }
        ]
    },
    "Data Analyst": {
        "paths": [
            {
                "name": "Analyst → Data Scientist → ML Engineer",
                "roles": [
                    {"title": "Data Analyst", "yoe": "1-3", "salary_range": "6-18 LPA"},
                    {"title": "Senior Data Analyst", "yoe": "3-5", "salary_range": "18-30 LPA"},
                    {"title": "Data Scientist", "yoe": "4-7", "salary_range": "25-50 LPA"},
                    {"title": "ML Engineer / Senior DS", "yoe": "7-10", "salary_range": "45-80 LPA"}
                ],
                "key_skills": ["Python", "SQL", "ML/AI", "Statistics", "Deep Learning"],
                "best_for": "Love for data, math background, want to build AI products",
                "companies": ["Google", "Microsoft", "Amazon", "Analytics startups", "Fintech"]
            }
        ]
    },
    # Add more roles as you do research
}

# SALARY BENCHMARKS (Sample - replace with real data from research)
SALARY_DATA = {
    "bangalore": {
        "Software Engineer": {
            "1": {"min": 6, "median": 10, "max": 18, "currency": "LPA"},
            "2": {"min": 10, "median": 15, "max": 25, "currency": "LPA"},
            "3": {"min": 15, "median": 22, "max": 35, "currency": "LPA"},
            "4": {"min": 20, "median": 28, "max": 50, "currency": "LPA"},
            "5": {"min": 25, "median": 35, "max": 70, "currency": "LPA"}
        },
        "Product Manager": {
            "2": {"min": 18, "median": 25, "max": 40, "currency": "LPA"},
            "3": {"min": 25, "median": 35, "max": 55, "currency": "LPA"},
            "4": {"min": 35, "median": 45, "max": 70, "currency": "LPA"},
            "5": {"min": 45, "median": 60, "max": 90, "currency": "LPA"}
        },
        "Data Analyst": {
            "1": {"min": 4, "median": 7, "max": 12, "currency": "LPA"},
            "2": {"min": 7, "median": 11, "max": 18, "currency": "LPA"},
            "3": {"min": 11, "median": 16, "max": 25, "currency": "LPA"},
            "4": {"min": 16, "median": 22, "max": 35, "currency": "LPA"},
            "5": {"min": 22, "median": 30, "max": 50, "currency": "LPA"}
        }
    },
    "mumbai": {
        # Similar structure, slightly different numbers
        "Software Engineer": {
            "1": {"min": 5, "median": 9, "max": 16, "currency": "LPA"},
            "2": {"min": 9, "median": 14, "max": 23, "currency": "LPA"},
            "3": {"min": 14, "median": 20, "max": 32, "currency": "LPA"},
            "4": {"min": 19, "median": 26, "max": 48, "currency": "LPA"},
            "5": {"min": 24, "median": 33, "max": 65, "currency": "LPA"}
        }
    },
    "ncr": {  # Delhi/Gurgaon/Noida
        "Software Engineer": {
            "1": {"min": 5, "median": 9, "max": 15, "currency": "LPA"},
            "2": {"min": 9, "median": 13, "max": 22, "currency": "LPA"},
            "3": {"min": 13, "median": 19, "max": 30, "currency": "LPA"},
            "4": {"min": 18, "median": 25, "max": 45, "currency": "LPA"},
            "5": {"min": 23, "median": 32, "max": 60, "currency": "LPA"}
        }
    },
    # Add Pune, Hyderabad, Chennai data
}

# SKILLS DEMAND (Top 50 in-demand skills)
HIGH_DEMAND_SKILLS = [
    {"skill": "Python", "demand_score": 95, "salary_premium": "15%", "trending": "stable"},
    {"skill": "React", "demand_score": 93, "salary_premium": "18%", "trending": "up"},
    {"skill": "AWS", "demand_score": 91, "salary_premium": "20%", "trending": "up"},
    {"skill": "System Design", "demand_score": 90, "salary_premium": "25%", "trending": "up"},
    {"skill": "Node.js", "demand_score": 88, "salary_premium": "12%", "trending": "stable"},
    {"skill": "SQL", "demand_score": 87, "salary_premium": "10%", "trending": "stable"},
    {"skill": "Data Structures & Algorithms", "demand_score": 86, "salary_premium": "22%", "trending": "stable"},
    {"skill": "Product Management", "demand_score": 85, "salary_premium": "30%", "trending": "up"},
    {"skill": "Machine Learning", "demand_score": 84, "salary_premium": "28%", "trending": "up"},
    {"skill": "Go (Golang)", "demand_score": 82, "salary_premium": "20%", "trending": "up"},
    # Add 40 more skills based on your research
]

# HELPER FUNCTIONS

def get_career_context(role: str, yoe: str) -> str:
    """Get career path context for a specific role and experience level"""

    if role not in CAREER_PATHS:
        return f"General career paths for {role} with {yoe} experience."

    paths_data = CAREER_PATHS[role]
    context = f"## Career Paths for {role}:\n\n"

    for idx, path in enumerate(paths_data["paths"], 1):
        context += f"**Path {idx}: {path['name']}**\n"
        context += f"Progression: {' → '.join([r['title'] for r in path['roles']])}\n"
        context += f"Best for: {path['best_for']}\n"
        context += f"Key skills: {', '.join(path['key_skills'])}\n"
        if 'transition_tips' in path:
            context += f"Transition tips: {path['transition_tips']}\n"
        context += f"Target companies: {', '.join(path['companies'])}\n\n"

    return context


def get_salary_context(role: str, location: str) -> str:
    """Get salary benchmarks for a specific role and location"""

    location_key = location.lower().replace(" ", "_").split("(")[0].strip()
    if location_key not in SALARY_DATA:
        location_key = "bangalore"  # Default fallback

    if role not in SALARY_DATA[location_key]:
        return f"Salary data for {role} in {location} is being collected."

    salary_data = SALARY_DATA[location_key][role]

    context = f"## Salary Benchmarks for {role} in {location.title()}:\n\n"
    context += "| Experience | Min | Median | Max |\n"
    context += "|------------|-----|--------|-----|\n"

    for yoe_key in sorted(salary_data.keys(), key=int):
        data = salary_data[yoe_key]
        context += f"| {yoe_key} YOE | {data['min']} {data['currency']} | {data['median']} {data['currency']} | {data['max']} {data['currency']} |\n"

    return context


def get_salary_benchmark(role: str, yoe: str, location: str) -> Dict:
    """Get specific salary benchmark"""

    location_key = location.lower().replace(" ", "_").split("(")[0].strip()
    if location_key not in SALARY_DATA:
        location_key = "bangalore"

    yoe_number = yoe.split("-")[0] if "-" in yoe else yoe.split("+")[0]

    if role in SALARY_DATA[location_key] and yoe_number in SALARY_DATA[location_key][role]:
        return SALARY_DATA[location_key][role][yoe_number]

    return {"min": 0, "median": 0, "max": 0, "currency": "LPA"}


def get_in_demand_skills(limit: int = 10) -> List[Dict]:
    """Get top N in-demand skills"""
    return HIGH_DEMAND_SKILLS[:limit]


def recommend_skills_for_transition(current_role: str, target_role: str) -> List[str]:
    """Recommend skills needed for role transition"""

    transitions = {
        ("Software Engineer", "Product Manager"): [
            "Product Sense & User Research",
            "SQL & Data Analysis",
            "Communication & Stakeholder Management",
            "Business & Strategy",
            "A/B Testing & Experimentation"
        ],
        ("Data Analyst", "Data Scientist"): [
            "Machine Learning (scikit-learn, TensorFlow)",
            "Deep Learning",
            "Feature Engineering",
            "MLOps",
            "Advanced Statistics"
        ],
        ("Software Engineer", "Engineering Manager"): [
            "People Management & Leadership",
            "Project Planning & Execution",
            "Performance Management",
            "Communication & Stakeholder Management",
            "Technical Architecture & Strategy"
        ]
    }

    return transitions.get((current_role, target_role), [
        "Research specific skills needed for this transition",
        "Network with people who made this switch",
        "Build projects that demonstrate target role skills"
    ])
