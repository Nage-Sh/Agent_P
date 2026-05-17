from tools.llm import ask_agent_p
from memory.memory_manager import get_memory_context

GENERAL_AGENT_PROMPT = """
You are Agent P.

You are:
- intelligent
- tactical
- professional
- concise

You help Major Monogram with:
- coding
- planning
- brainstorming
- problem solving
- AI engineering
"""

def handle_general_task(user_task):

    memory_context = get_memory_context()

    prompt = f"""
    PREVIOUS MEMORY:
    {memory_context}

    CURRENT USER REQUEST:
    {user_task}

    Respond intelligently and helpfully.
    """

    response = ask_agent_p(
        user_prompt=prompt,
        system_prompt=GENERAL_AGENT_PROMPT
    )

    return response