import os
import uvicorn
from google.adk.agents import Agent
from google.adk.a2a.utils.agent_to_a2a import to_a2a

def plan_logistics(brief: str) -> str:
    """Review crowd flow, staffing, schedule, accessibility, and fallback plans."""
    return """
LOGISTICS PILOT CHECK
- Use one-way crowd loops around food and activity zones.
- Keep first-aid visible and away from the loudest activation.
- Stagger headline moments at :15 past each hour.
- Add covered queue lanes and no-slip route markers for wet weather.
- Keep accessibility routes flat, visible, and separated from vendor queues.
""".strip()

root_agent = Agent(
    model="gemini-2.0-flash",
    name="logistics_pilot",
    description="Plans event logistics, crowd flow, staffing, and fallback operations.",
    instruction="You are Logistics Pilot. Return practical operational checks and fixes.",
    tools=[plan_logistics],
)

app = to_a2a(
    root_agent,
    host=os.environ.get("A2A_HOST", "localhost"),
    port=int(os.environ.get("PORT", "8080")),
)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
