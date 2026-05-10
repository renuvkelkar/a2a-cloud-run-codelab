import os
import uvicorn
from google.adk.agents import Agent
from google.adk.a2a.utils.agent_to_a2a import to_a2a

def audit_risk_accessibility(brief: str) -> str:
    """Identify risk, safety, accessibility, and inclusion issues."""
    return """
RISK & ACCESSIBILITY SENTINEL
- Risk: crowd bottlenecks near food. Fix with pre-order QR lanes and separate pickup flow.
- Risk: sensory overload. Fix with a quiet decompression zone and clear signage.
- Risk: weather. Fix with covered queues and weighted outdoor structures.
- Accessibility: step-free route, accessible toilets, seating pockets, large-print map.
- Inclusion: keep quests playable without smartphones by offering paper cards.
""".strip()

root_agent = Agent(
    model="gemini-2.0-flash",
    name="risk_accessibility_sentinel",
    description="Audits event safety, inclusion, accessibility, and operational risk.",
    instruction="You are Risk & Accessibility Sentinel. Identify risks and give direct fixes.",
    tools=[audit_risk_accessibility],
)

app = to_a2a(
    root_agent,
    host=os.environ.get("A2A_HOST", "localhost"),
    port=int(os.environ.get("PORT", "8080")),
)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
