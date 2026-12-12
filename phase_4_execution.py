# File 4: phase_4_execution.py
# (Covers Pipeline Step 9: Invoke or Stream)

from langchain_core.messages import HumanMessage
from phase_3_agent import agent
from pprint import pprint # <-- Add this import

if __name__ == "__main__":
    print('--- Starting Pipeline Step 9: Execution ---')

    user_request = "Please look at my network diagram. What are the security risks?"

    # ==========================================
    # STEP 9: INVOKE THE AGENT
    # ==========================================

    response = agent.invoke({"messages": [HumanMessage(content=user_request)]})

    # --- WHAT YOU HAD BEFORE ---
    print("\n--- Final Output ---")
    print(response['messages'][-1].content)

    # --- NEW: SEE THE PIPELINE IN ACTION ---
    print("\n\n=== THE HIDDEN CONVERSATION (Turns 1-4) ===")
    pprint(response['messages'])
