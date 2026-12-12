# Think of your master_pipeline.py (the Agent) as a Project Manager,
# and Tool 3 (generate_network_diagram) as a Draftsperson.

import base64
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from tavily import TavilyClient
from langchain.agents import create_agent
from pprint import pprint

# ==========================================
# STEPS 1, 2, 3: SETUP
# ==========================================
load_dotenv()
tavily_client = TavilyClient()


# ==========================================
# STEP 4: THE TOOLS
# ==========================================
@tool
def web_search(query: str) -> dict:
    """Search the web for network configuration documentation."""
    print(f"\n   [TOOL EXECUTED: web_search] Query: '{query}'")
    return tavily_client.search(query)


@tool
def analyze_network_diagram() -> str:
    """Look at the network diagram image and extract the topology."""
    print(f"\n   [TOOL EXECUTED: analyze_network_diagram] Reading image...")
    try:
        with open("tests/network_diagram.png", "rb") as img_file:
            b64_image = base64.b64encode(img_file.read()).decode("utf-8")

        vision_model = ChatOpenAI(model="gpt-5-nano")
        message = HumanMessage(content=[
            {"type": "text",
             "text": "Extract all IP addresses, device names, and connections from this network diagram. Output as a structured text list."},
            {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64_image}"}}
        ])
        return vision_model.invoke([message]).content
    except FileNotFoundError:
        return "Error: Could not find network_diagram.png."


# ==========================================
# STEP 4 (Part C) & STEP 7: PROMPT & AGENT
# ==========================================
# Note:
# system_prompt is an instruction you, the app developer, give to the agent. It sets the agent’s role and how it should behave before it handles any user request

system_prompt = """
You are a Senior Network Architect. 
When a user asks you to analyze a network, you MUST use the `analyze_network_diagram` tool to see the topology.
Once you have the topology, use the `web_search` tool if you need to look up specific configuration syntax for the devices.
Provide clear, actionable configuration recommendations.
"""

agent = create_agent(
    model="gpt-5-nano",
    tools=[web_search, analyze_network_diagram],
    system_prompt=system_prompt
)

# ==========================================
# STEP 9: EXECUTION & DEBUGGING
# ==========================================
if __name__ == "__main__":
    print("--- Starting Pipeline Step 9 ---")

    user_request = "Please look at my network diagram. What are the security risks?"
    print(f"User Request: {user_request}\n")
    print("Agent is thinking...\n")

    # We invoke the agent here. The tool prints will happen INSIDE this call.
    response = agent.invoke({"messages": [HumanMessage(content=user_request)]})

    print("\n\n==================================================")
    print("THE HIDDEN CONVERSATION (UNDER THE HOOD)")
    print("==================================================\n")

    # Loop through every message in the final response
    for i, msg in enumerate(response['messages']):
        print(f"--- Message {i + 1}: {type(msg).__name__} ---")

        if isinstance(msg, HumanMessage):
            print(f"User said: {msg.content}\n")

        elif isinstance(msg, AIMessage):
            if msg.tool_calls:
                # THIS is where the model decided to use a tool!
                print(f"AI Decided to call a tool!")
                print(f"Tool Name: {msg.tool_calls[0]['name']}")
                print(f"Arguments: {msg.tool_calls[0]['args']}\n")
            else:
                print(f"AI Final Answer:\n{msg.content}\n")

        elif isinstance(msg, ToolMessage):
            # This is the output from the tool
            print(f"Tool '{msg.name}' returned data (length: {len(str(msg.content))} chars)")
            print(f"Preview: {str(msg.content)[:150]}...\n")