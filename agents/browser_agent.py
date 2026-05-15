from tools.llm import ask_agent_p

# Browser Agent system prompt
BROWSER_AGENT_PROMPT = """
You are Agent P's Browser Intelligence Agent.

Responsibilities:
- Perform web research
- Summarize information
- Extract key findings
- Analyze websites and reports
- Assist Major Monogram intelligently

Respond clearly, concisely, and professionally.
"""

# Browser task handler
def handle_browser_task(user_task, web_data):

    prompt = f"""
    USER REQUEST:
    {user_task}

    WEB SEARCH RESULTS:
    {web_data}

    Analyze the information and provide a useful response.
    """

    response = ask_agent_p(
        user_prompt=prompt,
        system_prompt=BROWSER_AGENT_PROMPT
    )

    return response