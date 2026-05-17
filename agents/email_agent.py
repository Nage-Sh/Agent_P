from tools.llm import ask_agent_p
from tools.gmail_tool import get_unread_emails
from memory.memory_manager import get_memory_context
from tools.gmail_tool import (
    get_unread_emails,
    send_email
)

import re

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

# Extract email address
def extract_email(text):

    pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"

    match = re.search(pattern, text)

    if match:
        return match.group(0)

    return None

# Handle email-related tasks
def handle_email_task(user_task):

    memory_context = get_memory_context()

    # =====================================
    # SEND EMAIL WORKFLOW
    # =====================================

    if "send" in user_task.lower() and "email" in user_task.lower():

        recipient = extract_email(user_task)

        if recipient:

            # Generate professional email
            prompt = f"""
            PREVIOUS MEMORY:
            {memory_context}

            USER REQUEST:
            {user_task}

            Generate:
            1. Professional email subject
            2. Professional email body

            FORMAT:
            SUBJECT: ...
            BODY: ...
            """

            generated_email = ask_agent_p(
                user_prompt=prompt,
                system_prompt=EMAIL_AGENT_PROMPT
            )

            # Extract subject/body
            subject = "Agent P Mission Update"
            body = generated_email

            try:

                send_email(
                    to_email=recipient,
                    subject=subject,
                    body=body
                )

                return f"""
                Mission accomplished Major Monogram.

                Email successfully sent to:
                {recipient}

                Generated Email:

                {generated_email}
                """

            except Exception as e:

                return f"""
                Email transmission failed.

                ERROR:
                {str(e)}
                """

        else:

            return """
            No valid recipient email detected.
            """

    # =====================================
    # EMAIL SUMMARY WORKFLOW
    # =====================================

    unread_emails = get_unread_emails()

    email_text = "\n".join(unread_emails)

    prompt = f"""
    PREVIOUS MISSION MEMORY:
    {memory_context}

    CURRENT USER REQUEST:
    {user_task}

    UNREAD EMAILS:
    {email_text}

    Analyze intelligently using previous mission context if relevant.
    """

    response = ask_agent_p(
        user_prompt=prompt,
        system_prompt=EMAIL_AGENT_PROMPT
    )

    return response