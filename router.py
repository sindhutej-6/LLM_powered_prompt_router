import os
from openai import OpenAI
from dotenv import load_dotenv
from prompts import EXPERT_PROMPTS

load_dotenv()

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("OPENAI_API_KEY")
)

def route_and_respond(message, intent_data):
    intent = intent_data.get("intent", "unclear")

    if intent == "unclear" or intent not in EXPERT_PROMPTS:
        return ("I'm not sure how to help with that. Are you looking for help with "
                "coding, data analysis, writing, or career advice?")

    system_prompt = EXPERT_PROMPTS[intent]

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Router Error: {e}"