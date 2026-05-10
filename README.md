
# A2A Cloud Run Codelab: Festival Mission Control

Deploy Google ADK agents as A2A services on Cloud Run.

## Agents

* Vibe Scout
* Logistics Pilot
* Budget Oracle
* Sponsor Matchmaker
* Risk & Accessibility Sentinel

## Codelab source

docs/codelab.md

## Deploy

export PROJECT_ID="YOUR_PROJECT_ID"
export REGION="us-central1"

./deploy_agents.sh
./update_agent_hosts.sh
./print_urls.sh

## Run Mission Control

pip install -r requirements.txt
python mission_control/main.py
