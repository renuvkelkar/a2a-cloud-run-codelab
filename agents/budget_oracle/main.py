import os
import re
import uvicorn
from google.adk.agents import Agent
from google.adk.a2a.utils.agent_to_a2a import to_a2a

def plan_budget(brief: str) -> str:
    """Create a practical budget split from the event brief."""
    match = re.search(r"£\\s?([0-9,]+)|budget[:=]\\s*([0-9,]+)", brief, flags=re.I)
    raw = next((x for x in (match.groups() if match else []) if x), "18000")
    budget = int(raw.replace(",", ""))

    split = {
        "lighting and set pieces": 0.26,
        "performers and hosts": 0.20,
        "vendor support": 0.15,
        "safety and staffing": 0.17,
        "content and social capture": 0.10,
        "contingency": 0.12,
    }

    lines = ["BUDGET ORACLE PLAN"]
    for item, pct in split.items():
        lines.append(f"- {item}: £{budget * pct:,.0f}")
    lines.append("- Rule: protect safety, staffing, and contingency before spectacle spend.")
    return "\\n".join(lines)

root_agent = Agent(
    model="gemini-2.0-flash",
    name="budget_oracle",
    description="Creates budget splits and trade-off rules for events.",
    instruction="You are Budget Oracle. Return a clear budget split and trade-off rule.",
    tools=[plan_budget],
)

app = to_a2a(
    root_agent,
    host=os.environ.get("A2A_HOST", "localhost"),
    port=int(os.environ.get("PORT", "8080")),
)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
