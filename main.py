from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# 1. Load keys
load_dotenv()

# 2. Test the connection
def test_connection():
    print("Testing OpenAI connection...")
    model = ChatOpenAI(model="gpt-5-nano")
    response = model.invoke("Say 'System Online'")
    print(f"Model says: {response.content}")


if __name__ == "__main__":
    test_connection()