import sqlite3
from datetime import datetime

# Database path
DB_PATH = "memory/agent_p_memory.db"

# Initialize database
def initialize_memory():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS mission_history (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_input TEXT,

        selected_agent TEXT,

        agent_response TEXT,

        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()

# Save mission
def save_mission(user_input, selected_agent, agent_response):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    cursor.execute("""
    INSERT INTO mission_history (
        user_input,
        selected_agent,
        agent_response,
        timestamp
    )

    VALUES (?, ?, ?, ?)
    """, (
        user_input,
        selected_agent,
        agent_response,
        timestamp
    ))

    conn.commit()
    conn.close()

# Fetch recent missions
def get_recent_missions(limit=5):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(f"""
    SELECT user_input,
           selected_agent,
           agent_response,
           timestamp

    FROM mission_history

    ORDER BY id DESC

    LIMIT {limit}
    """)

    missions = cursor.fetchall()

    conn.close()

    return missions

# Format recent memory for prompts
def get_memory_context(limit=5):

    missions = get_recent_missions(limit)

    context = ""

    for mission in missions:

        context += f"""
User Input:
{mission[0]}

Selected Agent:
{mission[1]}

Agent Response:
{mission[2]}

Timestamp:
{mission[3]}

-----------------------
"""

    return context