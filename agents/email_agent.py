from tools.llm import ask_agent_p
from tools.gmail_tool import get_unread_emails
from memory.memory_manager import get_memory_context

# Prompt Creation
memory_context = get_memory_context()

# Email Agent system prompt
EMAIL_AGENT_PROMPT = """
You are Agent P's Email Operations Agent.

Responsibilities:
- Analyze unread emails
- Summarize inbox activity
- Identify important messages
- Highlight urgent communications
- Assist Major Monogram professionally

Respond clearly and intelligently.
"""

# Handle email-related tasks
def handle_email_task(user_task):

    # Step 1: Fetch real unread emails
    unread_emails = get_unread_emails()

    # Convert email list into readable text
    email_text = "\n".join(unread_emails)

    # Step 2: Build prompt
    memory_context = get_memory_context()

    prompt = f"""
    PREVIOUS MISSION MEMORY:
    {memory_context}

    CURRENT USER REQUEST:
    {user_task}

    UNREAD EMAILS:
    {email_text}

    Analyze intelligently using previous mission context if relevant.
    """
    
    # Step 3: Ask LLM
    response = ask_agent_p(
        user_prompt=prompt,
        system_prompt=EMAIL_AGENT_PROMPT
    )

    return response