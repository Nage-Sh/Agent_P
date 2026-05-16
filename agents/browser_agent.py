from tools.llm import ask_agent_p
from tools.browser_tool import search_web

# Browser Agent system prompt
BROWSER_AGENT_PROMPT = """
You are Agent P's Browser Intelligence Agent.

Responsibilities:
- Perform web research
- Analyze search results
- Extract useful insights
- Summarize findings professionally

Respond clearly and intelligently to Major Monogram.
"""

# Browser task handler
def handle_browser_task(user_task):

    # Step 1: Search the web
    web_results = search_web(user_task)

    # Step 2: Build analysis prompt
    prompt = f"""
    USER REQUEST:
    {user_task}

    SEARCH RESULTS:
    {web_results}

    Analyze and summarize the useful information.
    """

    # Step 3: Ask LLM
    response = ask_agent_p(
        user_prompt=prompt,
        system_prompt=BROWSER_AGENT_PROMPT
    )

    return response