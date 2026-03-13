import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from prompts import CLASSIFIER_SYSTEM_PROMPT

load_dotenv()

# Groq uses the OpenAI SDK format
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("OPENAI_API_KEY")
)

def classify_intent(message: str):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": CLASSIFIER_SYSTEM_PROMPT},
                {"role": "user", "content": message}
            ],
            # Ensures the LLM strictly follows the JSON structure
            response_format={"type": "json_object"}
        )
        
        content = response.choices[0].message.content
        return json.loads(content)
    
    except Exception as e:
        print(f"Classifier Error: {e}")
        return {"intent": "unclear", "confidence": 0.0}