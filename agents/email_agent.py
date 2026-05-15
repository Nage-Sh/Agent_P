from tools.llm import ask_agent_p

# Email Agent system prompt
EMAIL_AGENT_PROMPT = """
You are Agent P's Email Operations Agent.

Responsibilities:
- Summarize emails
- Extract important information
- Identify urgent emails
- Generate concise responses
- Assist Major Monogram professionally

Respond clearly and intelligently.
"""

# Email processing function
def handle_email_task(user_task, email_data):

    prompt = f"""
    USER REQUEST:
    {user_task}

    EMAIL CONTENT:
    {email_data}

    Analyze and respond appropriately.
    """

    response = ask_agent_p(
        user_prompt=prompt,
        system_prompt=EMAIL_AGENT_PROMPT
    )

    return response