import os
import uvicorn
from google.adk.agents import Agent
from google.adk.a2a.utils.agent_to_a2a import to_a2a

def match_sponsors(brief: str) -> str:
    """Suggest sponsor categories and activation ideas for the event."""
    return """
SPONSOR MATCHMAKER PLAN
- Indie game studio sponsor: playable demo zone with branded quest cards.
- Sustainable drinks partner: reusable cup system with collectible cup art.
- Local art school partner: student projection-mapping showcase.
- Audio brand partner: headphone listening cave for quieter immersion.
- Sponsor rule: every sponsor must improve the guest experience, not just place logos.
""".strip()

root_agent = Agent(
    model="gemini-2.0-flash",
    name="sponsor_matchmaker",
    description="Finds sponsor categories that improve the event experience.",
    instruction="You are Sponsor Matchmaker. Suggest useful sponsors and activation partners.",
    tools=[match_sponsors],
)

app = to_a2a(
    root_agent,
    host=os.environ.get("A2A_HOST", "localhost"),
    port=int(os.environ.get("PORT", "8080")),
)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
