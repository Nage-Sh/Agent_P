from agents.orchestrator import route_mission
from agents.email_agent import handle_email_task

# Mock email database
mock_email = """
Subject: Google Internship Opportunity

Hello Nagesh,

We noticed your AI systems project and would like to invite you for an interview discussion next week.

Best Regards,
Recruitment Team
"""

# User mission
user_input = input("Major Monogram: ")

# Route mission
selected_agent = route_mission(user_input)

print("\n===== ORCHESTRATOR =====")
print(f"Selected Agent: {selected_agent}")

# Execute selected agent
if selected_agent == "EMAIL_AGENT":

    print("\n===== EMAIL AGENT =====")

    response = handle_email_task(
        user_task=user_input,
        email_data=mock_email
    )

    print("\nAgent P:")
    print(response)

else:

    print("\nAgent P:")
    print("Mission type currently unsupported.")