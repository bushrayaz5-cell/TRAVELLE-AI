# TRAVEL PLANNER AGENT
import json
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("MODEL")


def fake_weather(city):
    return f"{city}: 31C , sunny"


def convert_currency(expression):
    return f"{expression}:*130"


TOOLS_OF_TRIP = {
    "fake_weather": fake_weather,
    "convert_currency": convert_currency
}


class Agent:
    def __init__(self, name, role):
        self.name = name
        self.system = f"You are the {name}. {role}"

    def run(self, task, context=""):
        prompt = f"Context:\n{context}\n\nTask: {task}"

        r = client.models.generate_content(
            model=MODEL,
            contents=f"{self.system}\n\n{prompt}"
        )

        return r.text




# Initialize Agents
budget = Agent("budget", "produce the cost split into pkr.")
writer = Agent("Writer", "produce a day by day plan")
reviewer = Agent("Reviewer", "Reply APPROVED, or list what to fix.")


# Define Workers
WORKERS = {
    "budget": budget,
    "writer": writer
}


# Planner Prompt
PLANNER = """You are the orchestrator. Split the goal
into steps for these workers: budget, writer.
Reply ONLY with JSON:
{"steps": [{"worker": "...", "task": "..."}]}"""


# Task Planning Function
def plan(goal):
    r = client.models.generate_content(
        model=MODEL,
        contents=f"{PLANNER}\n\n{goal}",
        config={
            "response_mime_type": "application/json"
        }
    )

    return json.loads(r.text)["steps"]


# Tool Agent
def ToolAgent(agent, task):
    weather = fake_weather("Lahore")
    currency = convert_currency("20 USD")

    context = f"""weather information: {weather} Currency conversion: {currency}"""

    return budget.run(task, context)


result = ToolAgent(
    budget,
    "Prepare a travel budget in PKR 50000 using the weather and currency information."
)

print(result)


# Multi-Agent Orchestration
def orchestrate(goal, max_revisions=1):
    context, output = "", ""

    # 1. Delegate tasks to workers
    for step in plan(goal):

        worker_name = step["worker"].lower()
        worker = WORKERS.get(worker_name, writer)

        # Budget agent uses its tools
        if worker_name == "budget":
            weather = fake_weather("Lahore")
            currency = convert_currency("20 USD")

            tool_context = f"""
            Weather: {weather}
            Currency: {currency}
            """

            output = worker.run(step["task"], tool_context)

        else:
            output = worker.run(step["task"], context)

        context += f"\n[{worker.name}]\n{output}"

        print(f"--> hand-off: {worker.name} | task: {step['task']}")

    # 2. Reviewer checks the final output
    draft = output

    for i in range(max_revisions):

        review = reviewer.run(
            "Check arithmetic, accuracy and consistency. "
            "Reply APPROVED if correct. Otherwise list only essential corrections.",
            draft
        )

        print(f"--> reviewer says: {review[:80]}")

        if review.strip().upper().startswith("APPROVED"):
            break

        # Writer fixes the issues
        draft = writer.run(
            f"Correct only these issues:\n{review}",
            draft
        )

    return draft


# Execute the multi-agent system
print(orchestrate(
    "Prepare a travel plan and budget for Lahore in PKR with weather information.",
    max_revisions=1
))
