from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from langchain.agents import create_agent
import math

# # Set your API key (or set it in your terminal/env file)
# os.environ["OPENAI_API_KEY"] = "sk-your-api-key-here"

model = init_chat_model("openai:gpt-4o-mini")

@tool
def add(a: float, b:float) -> float:
    """Add two numbers together. Use for addition operations."""
    return a + b

@tool
def multiply(a: float, b:float) -> float:
    """Multiply two numbers together. Use for multiplication operations."""
    return a * b

@tool
def divide(a: float, b:float) -> float:
    """Divide the first number by the second number. Returns error if dividing by zero."""
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

@tool
def square_root(number: float) -> float:
    """Calculate the square root of a number."""
    if number < 0:
        return "Error: Cannot takke the suare root of a negative number."
    return math.sqrt(number)

agent = create_agent(
    model=model,
    tools=tools,
)

def run_agent(question: str):
    """Run the agent and print the execution trace."""
    print(f"User: {question}")
    print("-" * 50)

    result = agent.invoke({
        "messages": [("User", question)]
    })
    print(f"Agent: {result}")
    