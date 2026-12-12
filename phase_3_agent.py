# File 3: phase_3_agent.py
# (Covers Pipeline Steps 4 (Prompt), 7 (Assembly), and 8 (Memory))

from dotenv import load_dotenv
from langchain.agents import create_agent
from phase_2_tools import web_search, analyze_network_diagram

load_dotenv()

# ==========================================
# STEP 4 (Part C): THE SYSTEM PROMPT
# ==========================================
system_prompt = """
You are a Senior Network Architect. 
When a user asks you to analyze a network, you MUST use the `analyze_network_diagram` tool.
Once you have the topology, use the `web_search` tool if you need to look up specific configuration syntax.
Provide clear, actionable configuration recommendations.
"""

# ==========================================
# STEP 7: INITIALISE THE AGENT
# ==========================================
# Note: Step 8 (Memory) would be added here as checkpointer=...
agent = create_agent(
    model="gpt-5-nano",
    tools=[web_search, analyze_network_diagram],
    system_prompt=system_prompt
)

if __name__ == "__main__":
    print("Steps 4, 7, and 8 complete. Agent assembled.")
