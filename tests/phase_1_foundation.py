# File 1: phase_1_foundation.py
# Covers Pipeline Steps 1, 2, and 3)

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# ==========================================
# STEP 1: LOAD ENVIRONMENT
# ==========================================
load_dotenv()


# ==========================================
# STEP 2 & 3: CHOOSE AND CUSTOMISE THE MODEL
# ==========================================
def test_connection():
    print("Testing OpenAI connection...")

    # STEP 2: Choose Provider & Model (OpenAI, gpt-5-nano)
    # STEP 3: Customise the Model (temperature, max tokens)
    model = ChatOpenAI(
        model="gpt-5-nano",
        temperature=0.0,  # Step 3: 0.0 = deterministic (no creativity)
        # max_completion_tokens=50  # Step 3: Limit the response length   (stopped the test: most likely, the 50-token completion cap was too small)
    )

    response = model.invoke("Say 'System Online'")
    print(f'Result: {response.content}')


if __name__ == "__main__":
    test_connection()

"""
NOTE:
Why temperature=0.0 and max_completion_tokens=50?
temperature=0.0: This is the smartest setting for a connection test. It tells the model to be 100% predictable.
If we set it to 0.7, the model might say "System Online!" or "System is online." With 0.0, it will always say exactly what you ask.

max_completion_tokens=50: The correct parameter name for the newest OpenAI models. It prevents the model from writing a 500-word essay when you just asked for two words.
"""
