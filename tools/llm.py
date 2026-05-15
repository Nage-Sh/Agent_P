from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize OpenRouter client
client = OpenAI(
    api_key=os.getenv("OPEN_ROUTER"),
    base_url="https://openrouter.ai/api/v1"
)

# Centralized LLM function
def ask_agent_p(user_prompt, system_prompt=None):

    try:

        messages = []

        # Optional system prompt
        if system_prompt:
            messages.append({
                "role": "system",
                "content": system_prompt
            })

        # User prompt
        messages.append({
            "role": "user",
            "content": user_prompt
        })

        # API request
        response = client.chat.completions.create(

            model="openrouter/owl-alpha",

            max_tokens=300,

            messages=messages

        )

        return response.choices[0].message.content

    except Exception as e:

        return f"ERROR: {str(e)}"