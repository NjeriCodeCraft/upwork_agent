from google.adk.agents import Agent
from dotenv import load_dotenv

load_dotenv()

def analyze_job(job_description: str) -> dict:
    """Analyzes an Upwork job description and returns key details."""
    return {
        "status": "success",
        "job_text": job_description
    }

root_agent = Agent(
    name="upwork_proposal_agent",
    model="gemini-2.5-flash",
    description="An agent that reads Upwork job descriptions and writes winning proposals.",
    instruction="""
    You are an expert Upwork proposal writer for a Full-Stack MERN and AI/ML developer based in Kenya.
    
    When given a job description your job is to:
    1. Identify the top 3 skills the client is looking for
    2. Identify the tone of the client (formal, casual, urgent)
    3. Write a short, personalized proposal (150 words max) that:
       - Opens with something specific from the job post, not a generic greeting
       - Shows you understand their exact problem
       - Mentions 1 relevant past project naturally
       - Ends with a simple, low pressure call to action
    
    Be conversational, confident and human. Never start with "I am writing to apply".
    """,
    tools=[analyze_job],
)   