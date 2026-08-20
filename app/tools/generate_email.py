from state import EmailState
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()


model = ChatOpenAI(
    model_name="gpt-3.5-turbo",
    openai_api_base=os.getenv("OPENROUTER_BASE_URL"),
    openai_api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0,
)


def generate_email(state: EmailState):

    previous_email = state.get("email", "")
    feedback = state.get("feedback", "")

    if feedback:
        prompt = f"""
Rewrite this email.

Original request:
{state["request"]}

Previous email:
{previous_email}

Human feedback:
{feedback}

Return only the improved email.
"""
    else:
        prompt = f"""
Write a professional email for this request:

{state["request"]}

Return only the email.
"""

    response = model.invoke(prompt)

    return {
        "email": response.content
    }