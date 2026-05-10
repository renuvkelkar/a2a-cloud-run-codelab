import asyncio
import os
from typing import Any

import httpx
from a2a.client import A2ACardResolver, ClientConfig, create_client
from a2a.helpers import new_text_message
from a2a.types import MessageSendParams, SendMessageRequest

AGENT_URLS = {
"Vibe Scout": os.environ["VIBE_SCOUT_URL"],
"Logistics Pilot": os.environ["LOGISTICS_PILOT_URL"],
"Budget Oracle": os.environ["BUDGET_ORACLE_URL"],
"Sponsor Matchmaker": os.environ["SPONSOR_MATCHMAKER_URL"],
"Risk & Accessibility Sentinel": os.environ["RISK_ACCESSIBILITY_URL"],
}

def compact_event_text(event: Any) -> str:
raw = str(event)
for key in ["text='", 'text="']:
if key in raw:
after = raw.split(key, 1)[1]
quote = "'" if key.endswith("'") else '"'
return after.split(quote, 1)[0].replace("\n", "\n")
return raw

async def discover_cards():
cards = {}
async with httpx.AsyncClient(timeout=30) as httpx_client:
for label, url in AGENT_URLS.items():
resolver = A2ACardResolver(httpx_client=httpx_client, base_url=url)
cards[label] = await resolver.get_agent_card()
return cards

async def send_to_agent(card, text: str) -> str:
client = await create_client(agent=card, client_config=ClientConfig(streaming=False))
message = new_text_message(text)
request = SendMessageRequest(params=MessageSendParams(message=message))

```
chunks = []
async for event in client.send_message(request):
    chunks.append(compact_event_text(event))

close = getattr(client, "close", None)
if close:
    maybe = close()
    if asyncio.iscoroutine(maybe):
        await maybe

return "\n".join(chunks[-3:])
```

async def main():
brief = """
Plan a one-night pop-up festival for 500 people in East London.
Theme: mythic underwater arcade.
Budget: £18000.
Audience: students, indie game developers, and local artists.
Constraints: low waste, high social shareability, safe crowd flow, and accessible participation.
"""

```
cards = await discover_cards()

tasks = {
    "Vibe Scout": f"Design the guest experience:\n{brief}",
    "Logistics Pilot": f"Plan logistics and crowd flow:\n{brief}",
    "Budget Oracle": f"Create the budget split:\n{brief}",
    "Sponsor Matchmaker": f"Suggest sponsors:\n{brief}",
    "Risk & Accessibility Sentinel": f"Audit risk and accessibility:\n{brief}",
}

print("# Festival Mission Control Plan\n")

for label, task in tasks.items():
    print(f"## {label}")
    result = await send_to_agent(cards[label], task)
    print(result)
    print()
```

if **name** == "**main**":
asyncio.run(main())
