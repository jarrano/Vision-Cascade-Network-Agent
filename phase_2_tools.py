# File 2: phase_2_tools.py
# (Covers Pipeline Step 4: Tools)

import base64
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from tavily import TavilyClient

load_dotenv()
tavily_client = TavilyClient()


# ==========================================
# STEP 4 (Part A): THE TOOLS (Web Search)
# ==========================================
@tool
def web_search(query: str) -> dict:
    """Search the web for network configuration documentation and best practices."""
    return tavily_client.search(query)


# ==========================================
# STEP 4 (Part B): THE TOOLS (Vision Pre-Processor)
# ==========================================
@tool
def analyze_network_diagram() -> str:
    """Look at the network diagram image and extract the topology."""
    try:
        with open("network_diagram.png", "rb") as img_file:
            b64_image = base64.b64encode(img_file.read()).decode("utf-8")

        vision_model = ChatOpenAI(model="gpt-5-nano")

        message = HumanMessage(content=[
            {"type": "text", "text": "Extract all IP addresses, device names, and connections."},
            {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64_image}"}}
        ])
        return vision_model.invoke([message]).content
    except FileNotFoundError:
        return "Error: Could not find network_diagram.png."


if __name__ == "__main__":
    print("--- Testing Step 4: Tools ---")
    print("Test 1: Web Search")
    print(web_search.invoke({"query": "EdgeRouter ER-X best practices setup"})['results'][0]['url'])

    print("\nTest 2: Vision Tool")
    print(analyze_network_diagram.invoke({}))