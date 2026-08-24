from dotenv import load_dotenv
from agent import run_agent

load_dotenv()

if __name__ == "__main__":
    user_input = input("Ask me about the weather: ")
    answer = run_agent(user_input)
    print(answer)