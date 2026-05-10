import os
import uvicorn
from google.adk.agents import Agent
from google.adk.a2a.utils.agent_to_a2a import to_a2a

def design_guest_experience(brief: str) -> str:
    """Create immersive festival experience ideas from a brief."""
    return """
VIBE SCOUT CONCEPT
- Signature entrance: a glowing mythic underwater arcade portal with QR-code story cards.
- Hero moment: a 7-minute projection show every hour.
- Social hook: hidden photo quests that unlock a secret dessert stall.
- Sound design: future jazz near food, high-energy DJ pocket near the stage.
""".strip()

root_agent = Agent(
    model="gemini-2.0-flash",
    name="vibe_scout",
    description="Creates memorable guest experiences for pop-up festivals.",
    instruction="You are Vibe Scout. Use the tool to design vivid, practical event experiences.",
    tools=[design_guest_experience],
)

app = to_a2a(
    root_agent,
    host=os.environ.get("A2A_HOST", "localhost"),
    port=int(os.environ.get("PORT", "8080")),
)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
