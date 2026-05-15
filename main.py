from agents.orchestrator import route_mission

user_input = input("Major Monogram: ")

selected_agent = route_mission(user_input)

print("\n===== MISSION ROUTING =====\n")

print(f"Selected Agent: {selected_agent}")