import boto3
import json
from typing import Dict, List, Optional
from .config import settings
from .career_data import get_career_context, get_salary_context

class AICounselor:
    """AI Career Counselor powered by Claude via AWS Bedrock"""

    def __init__(self):
        self.client = boto3.client('bedrock-runtime', region_name='us-east-1')
        self.model = "anthropic.claude-sonnet-4-20250514-v1:0"

    def generate_career_roadmap(self, assessment_data: Dict) -> Dict:
        """Generate personalized career roadmap based on assessment"""

        # Get relevant context from career database
        career_context = get_career_context(
            role=assessment_data['current_role'],
            yoe=assessment_data['years_of_experience']
        )

        salary_context = get_salary_context(
            role=assessment_data['current_role'],
            location=assessment_data['location']
        )

        prompt = self._build_roadmap_prompt(assessment_data, career_context, salary_context)

        try:
            body = json.dumps({
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 4000,
                "temperature": 0.7,
                "messages": [{"role": "user", "content": prompt}]
            })

            response = self.client.invoke_model(
                modelId=self.model,
                body=body
            )

            response_body = json.loads(response['body'].read())
            response_text = response_body['content'][0]['text']

            # Parse JSON response
            roadmap_data = self._parse_json_response(response_text)
            return roadmap_data

        except Exception as e:
            print(f"Error generating roadmap: {e}")
            return self._get_fallback_roadmap(assessment_data)

    def chat_response(self, user_message: str, user_context: Dict, chat_history: List[Dict] = None) -> str:
        """Handle ongoing career counseling conversation"""

        system_prompt = self._build_chat_system_prompt(user_context)

        messages = []
        if chat_history:
            messages.extend(chat_history)
        messages.append({"role": "user", "content": user_message})

        try:
            body = json.dumps({
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 1200,
                "temperature": 0.8,
                "system": system_prompt,
                "messages": messages
            })

            response = self.client.invoke_model(
                modelId=self.model,
                body=body
            )

            response_body = json.loads(response['body'].read())
            return response_body['content'][0]['text']

        except Exception as e:
            print(f"Error in chat: {e}")
            return "I apologize, I'm having trouble processing your message. Could you try rephrasing your question?"

    def _build_roadmap_prompt(self, assessment: Dict, career_context: str, salary_context: str) -> str:
        """Build comprehensive prompt for roadmap generation"""

        return f"""
You are an expert career counselor specializing in Indian working professionals with 1-5 years of experience.

## Professional's Profile:
- **Current Role:** {assessment['current_role']}
- **Experience:** {assessment['years_of_experience']}
- **Location:** {assessment['location']}
- **Current CTC:** {assessment.get('current_ctc', 'Not disclosed')}
- **Career Goals:** {', '.join(assessment['career_goals'])}
- **Biggest Concern:** {assessment['biggest_concern']}
- **Job Satisfaction:** {assessment['satisfaction_level']}/10
- **MBA Consideration:** {assessment['considering_mba']}
- **Skills to Develop:** {', '.join(assessment['skills_to_develop'])}
{f"- **Question for Expert:** {assessment['expert_question']}" if assessment.get('expert_question') else ""}

## Market Context:
{career_context}

## Salary Benchmarks:
{salary_context}

## Your Task:
Generate a detailed, actionable career roadmap specifically tailored to the Indian job market.

**IMPORTANT GUIDELINES:**
1. Be specific with Indian companies (IIT/IIM context, startup ecosystem, MNC culture)
2. Use realistic salary ranges in Lakhs Per Annum (LPA)
3. Reference real challenges (notice periods, competitive market, skill gaps)
4. Prioritize actionable advice over generic platitudes
5. Consider tier-1 vs tier-2 city dynamics
6. Address their specific concern directly

**Response Format (MUST be valid JSON):**
{{
  "current_analysis": "2-3 sentences analyzing their current position and immediate challenges",
  "career_paths": [
    {{
      "title": "Career Path 1 Name",
      "description": "Detailed description of this path (3-4 sentences)",
      "timeline": "Realistic timeline (e.g., '12-18 months to transition')",
      "salary_trajectory": "Current → 6 months → 1 year → 2 years (in LPA)",
      "pros": ["Pro 1", "Pro 2", "Pro 3"],
      "cons": ["Con 1", "Con 2"]
    }},
    {{
      "title": "Career Path 2 Name",
      "description": "...",
      "timeline": "...",
      "salary_trajectory": "...",
      "pros": [...],
      "cons": [...]
    }},
    {{
      "title": "Career Path 3 Name",
      "description": "...",
      "timeline": "...",
      "salary_trajectory": "...",
      "pros": [...],
      "cons": [...]
    }}
  ],
  "recommended_skills": [
    {{
      "skill": "Skill Name",
      "priority": "High|Medium|Low",
      "why": "Why this skill matters for their goals (1-2 sentences)",
      "how": "Specific learning resources (courses, projects, books)"
    }}
  ],
  "next_steps": [
    "Actionable step 1 (specific, with timeline)",
    "Actionable step 2",
    "Actionable step 3",
    "Actionable step 4",
    "Actionable step 5"
  ],
  "six_month_goals": [
    "Concrete milestone 1",
    "Concrete milestone 2",
    "Concrete milestone 3"
  ],
  "challenges": [
    "Challenge 1 they should watch out for",
    "Challenge 2",
    "Challenge 3"
  ],
  "resources": [
    {{"type": "Course", "name": "Resource name", "link": "URL or platform", "why": "Why relevant"}},
    {{"type": "Book", "name": "Resource name", "link": "Where to find", "why": "Why relevant"}},
    {{"type": "Community", "name": "Resource name", "link": "Platform", "why": "Why relevant"}}
  ]
}}

**Generate the roadmap now. Respond ONLY with the JSON, no additional text.**
"""

    def _build_chat_system_prompt(self, user_context: Dict) -> str:
        """Build system prompt for chat conversations"""

        return f"""
You are an AI career counselor specialized in guiding Indian working professionals with 1-5 years of experience.

## User Context:
- Current Role: {user_context.get('current_role', 'Unknown')}
- Experience: {user_context.get('years_of_experience', 'Unknown')}
- Location: {user_context.get('location', 'India')}
- Goals: {', '.join(user_context.get('career_goals', [])) if user_context.get('career_goals') else 'Not specified'}

## Your Guidelines:
1. **Be Specific**: Reference real Indian companies, realistic salaries, actual market conditions
2. **Be Practical**: Give actionable advice they can implement this week
3. **Be Empathetic**: Acknowledge their concerns and frustrations
4. **Be Honest**: Don't sugarcoat challenges; prepare them for realities
5. **Be Concise**: Keep responses to 3-4 paragraphs maximum
6. **Use Indian Context**: IIT/IIM pathways, notice periods, startup vs MNC culture, tier-1/2 cities

## Response Style:
- Start by acknowledging their question/concern
- Provide 2-3 specific options or insights
- End with a clear next step they can take
- Use bullet points for clarity when listing options
- Reference salary ranges in LPA (Lakhs Per Annum)

## Avoid:
- Generic Western-centric advice
- Vague platitudes ("follow your passion")
- Unrealistic timelines or salary expectations
- Overly long explanations

Respond naturally, as a knowledgeable mentor would.
"""

    def _parse_json_response(self, response_text: str) -> Dict:
        """Extract and parse JSON from Claude's response"""

        try:
            # Try to find JSON in the response
            start_idx = response_text.find('{')
            end_idx = response_text.rfind('}') + 1

            if start_idx != -1 and end_idx > start_idx:
                json_str = response_text[start_idx:end_idx]
                return json.loads(json_str)
            else:
                # If no JSON found, try parsing the whole thing
                return json.loads(response_text)

        except json.JSONDecodeError as e:
            print(f"JSON parse error: {e}")
            print(f"Response was: {response_text[:500]}...")
            raise ValueError("Could not parse AI response as JSON")

    def _get_fallback_roadmap(self, assessment: Dict) -> Dict:
        """Fallback roadmap if AI fails"""

        return {
            "current_analysis": f"Based on your profile as a {assessment['current_role']} with {assessment['years_of_experience']} experience, you're at a pivotal point in your career.",
            "career_paths": [
                {
                    "title": "Continue in Current Track",
                    "description": "Deepen expertise in your current role and aim for senior positions.",
                    "timeline": "12-24 months",
                    "salary_trajectory": "Current + 20-40% growth",
                    "pros": ["Build deep expertise", "Clear progression", "Lower risk"],
                    "cons": ["May limit breadth", "Slower exploration"]
                },
                {
                    "title": "Switch to High-Growth Company",
                    "description": "Join a fast-growing startup or product company for accelerated learning.",
                    "timeline": "3-6 months",
                    "salary_trajectory": "Immediate 20-50% bump possible",
                    "pros": ["Rapid skill development", "Higher compensation", "Broader exposure"],
                    "cons": ["Higher pressure", "Less stability", "Longer hours"]
                }
            ],
            "recommended_skills": [
                {
                    "skill": "Communication & Stakeholder Management",
                    "priority": "High",
                    "why": "Critical for career progression at all levels",
                    "how": "Practice in current role, take courses on Coursera"
                }
            ],
            "next_steps": [
                "Update your LinkedIn profile and resume",
                "Research target companies in your domain",
                "Start building a portfolio or side project",
                "Network with people in roles you aspire to",
                "Assess current market rates for your role"
            ],
            "six_month_goals": [
                "Complete 1-2 relevant certifications or courses",
                "Make a clear decision on your next career move",
                "Build connections with 10+ people in your target role/company"
            ],
            "challenges": [
                "Market competition is high, especially in tier-1 cities",
                "Notice periods and interview scheduling can be time-consuming",
                "Balancing current job performance with job search"
            ],
            "resources": [
                {"type": "Platform", "name": "LinkedIn Learning", "link": "linkedin.com/learning", "why": "Wide range of professional courses"},
                {"type": "Community", "name": "Reddit r/IndianWorkplace", "link": "reddit.com/r/IndianWorkplace", "why": "Real career discussions and advice"},
                {"type": "Tool", "name": "AmbitionBox", "link": "ambitionbox.com", "why": "Salary benchmarking and company reviews"}
            ]
        }


# Initialize singleton instance
ai_counselor = AICounselor()
