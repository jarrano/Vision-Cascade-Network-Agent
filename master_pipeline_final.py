import base64
import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from tavily import TavilyClient
from langchain.agents import create_agent
from pydantic import BaseModel, Field
from typing import List
from diagram_generator import generate_network_diagram as render_graphviz
from models import NetworkIR

# --- (Include your diagram_generator logic from the previous step here) ---
# from diagram_generator import generate_network_diagram as render_graphviz

load_dotenv()
tavily_client = TavilyClient()


# ==========================================
# THE TOOLS
# ==========================================

@tool
def web_search(query: str) -> dict:
    """Search the web for network configuration documentation and best practices."""
    print(f"\n   [TOOL EXECUTED: web_search] Query: '{query}'")
    return tavily_client.search(query)


@tool
def analyze_network_diagram() -> str:
    """Look at the network diagram image and extract the topology as a structured dictionary."""
    print(f"\n   [TOOL EXECUTED: analyze_network_diagram] Reading image...")
    try:
        with open("tests/network_diagram.png", "rb") as img_file:
            b64_image = base64.b64encode(img_file.read()).decode("utf-8")

        vision_model = ChatOpenAI(model="gpt-4o-mini")  # Note: gpt-5-nano might not exist for vision yet, use 4o-mini

        # We tell the vision model to output a JSON string so the Agent can parse it as a Dict/IR
        message = HumanMessage(content=[
            {"type": "text",
             "text": """Extract all IP addresses, device names, and connections. Output ONLY a valid JSON object. 
                     Format strictly like this: 
                     {
                       "title": "My Network",
                       "devices": [{"id": "SW1", "label": "Core Switch", "shape": "box", "color": "lightblue"}], 
                       "links": [{"source": "SW1", "target": "SW2", "label": "1G", "style": "solid"}]
                     }"""},
            {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64_image}"}}
        ])
        return vision_model.invoke([message]).content
    except FileNotFoundError:
        return "Error: Could not find network_diagram.png."


@tool
def generate_network_diagram(ir_json_string: str) -> str:
    """
    Takes the structured IR (JSON string) and renders it into a Graphviz PNG.
    Input must be the JSON extracted and enriched by the agent.
    """
    print(f"\n   [TOOL EXECUTED: generate_network_diagram] Rendering...")

    # 1. Parse the IR (The "?" resolved in your diagram)
    try:
        # 1. Parse the JSON the LLM gave us
        ir_data = json.loads(ir_json_string)

        # 2. Convert the JSON dictionary into your Pydantic model (Validation happens here)
        network_model = NetworkIR(**ir_data)

        # 3. ACTUALLY CALL GRAPHVIZ (from diagram_generator.py)
        file_path = render_graphviz(network_model, output_name="agent_generated_network")

        return f"Success! Real diagram generated at {file_path}"

    except json.JSONDecodeError:
        return "Error: The Agent passed invalid JSON to Tool 3."
    except Exception as e:
        # This will catch Pydantic validation errors and Graphviz errors!
        return f"Error during rendering: {str(e)}"

# The function of Tool 3 in your master_pipeline.py is simply to be the "bridge" between the AI Agent and your actual code.
# The AI Agent cannot write complex Python code on the fly; it can only pass data (like a JSON string) to a tool.

# ==========================================
# PROMPT & AGENT
# ==========================================

system_prompt = """
You are a Senior Network Architect. 
Your goal is to analyze an image, identify security risks, and generate a NEW, IMPROVED network diagram that fixes those risks.

You MUST follow this exact sequence:
1. Call `analyze_network_diagram` to get the initial IR (JSON).
2. Review the IR and use `web_search` to look up the specific device capabilities.
3. **REDESIGN THE TOPOLOGY:** Apply industry-standard security best practices. 
   - If the edge router connects directly to the internet without a dedicated security appliance (like a Next-Gen Firewall or IDS/IPS), you MUST insert a new device into the JSON.
   - Ensure the connections are routed logically through the new security boundary.
4. Call `generate_network_diagram`, passing the NEW, IMPROVED JSON string as the argument.
5. Explain the changes you made and WHY you made them in your final answer.
"""

agent = create_agent(
    model="gpt-4o",  # gpt-5-nano is likely a typo, use a model that supports vision and tool calling
    tools=[web_search, analyze_network_diagram, generate_network_diagram],
    system_prompt=system_prompt
)

# ==========================================
# EXECUTION
# ==========================================
if __name__ == "__main__":
    print("--- Starting Pipeline ---")

    user_request = "Please look at my network diagram. What are the security risks? Generate a cleaned-up version."

    # We invoke the agent. It will chain the tools automatically.
    response = agent.invoke({"messages": [HumanMessage(content=user_request)]})

    print("\n\n==================================================")
    print("THE HIDDEN CONVERSATION (UNDER THE HOOD)")
    print("==================================================\n")

    for i, msg in enumerate(response['messages']):
        print(f"--- Message {i + 1}: {type(msg).__name__} ---")

        if isinstance(msg, HumanMessage):
            print(f"User said: {msg.content}\n")

        elif isinstance(msg, AIMessage):
            if msg.tool_calls:
                print(f"AI Decided to call a tool!")
                # This loop handles cases where the AI calls multiple tools at once
                for tool_call in msg.tool_calls:
                    print(f"  -> Tool Name: {tool_call['name']}")
                    print(f"  -> Arguments: {str(tool_call['args'])[:200]}...\n")
            else:
                print(f"AI Final Answer:\n{msg.content}\n")

        elif isinstance(msg, ToolMessage):
            print(f"Tool '{msg.name}' returned data.")
            print(f"Preview: {str(msg.content)[:200]}...\n")

# Note
# I don't see the memory in master_pipeline_final.py?
# Answer:
# Because LangChain (specifically create_agent) handles it automatically in the background.
# In modern LangChain (create_agent), the Agent is a State Graph. The "memory" (the list of messages) is the "State."
# LangChain automatically appends the ToolMessage to the State and sends the whole State back to the LLM.