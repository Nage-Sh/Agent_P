from agents.orchestrator import route_mission
from agents.email_agent import handle_email_task
from agents.browser_agent import handle_browser_task

# Mock email data
mock_email = """
Subject: Google Internship Opportunity

Hello Nagesh,

We noticed your AI systems project and would like to invite you for an interview discussion next week.

Best Regards,
Recruitment Team
"""

# Mock browser/web data
mock_web_data = """
Recent AI Internship Openings:
- Google AI Research Internship
- Microsoft AI Engineering Internship
- OpenAI Research Residency

Recent News:
- AI agents and orchestration systems are becoming highly demanded in software engineering roles.
"""

# User mission
user_input = input("Major Monogram: ")

# Route mission
selected_agent = route_mission(user_input)

print("\n===== ORCHESTRATOR =====")
print(f"Selected Agent: {selected_agent}")

# EMAIL AGENT
if selected_agent == "EMAIL_AGENT":

    print("\n===== EMAIL AGENT =====")

    response = handle_email_task(
        user_task=user_input,
        email_data=mock_email
    )

    print("\nAgent P:")
    print(response)

# BROWSER AGENT
elif selected_agent == "BROWSER_AGENT":

    print("\n===== BROWSER AGENT =====")

    response = handle_browser_task(
        user_task=user_input,
        web_data=mock_web_data
    )

    print("\nAgent P:")
    print(response)

# GENERAL AGENT
else:

    print("\n===== GENERAL AGENT =====")

    print("\nAgent P:")
    print("General operations module currently active.")