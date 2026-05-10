id: a2a-cloud-run-festival-mission-control
summary: Deploy ADK agents as A2A services on Cloud Run and orchestrate them from Mission Control.
categories: AI, Agents, ADK, A2A, Cloud Run
tags: adk, a2a, cloud-run, agents, python
status: Published
authors: Renu Kelkar

# Festival Mission Control: ADK Agents over A2A on Cloud Run

## Overview

In this codelab, you deploy five Google ADK agents as independent A2A services on Cloud Run.

You will build:

* Vibe Scout
* Logistics Pilot
* Budget Oracle
* Sponsor Matchmaker
* Risk & Accessibility Sentinel
* Mission Control client

Mission Control discovers the remote agents through A2A Agent Cards and sends each agent a task over A2A.

## Architecture

Mission Control client
↓ A2A Agent Card discovery
↓ A2A message/send
Cloud Run services
├── a2a-vibe-scout
├── a2a-logistics-pilot
├── a2a-budget-oracle
├── a2a-sponsor-matchmaker
└── a2a-risk-accessibility

## Prerequisites

export PROJECT_ID="YOUR_PROJECT_ID"
export REGION="us-central1"

gcloud config set project "$PROJECT_ID"

gcloud auth login
gcloud auth application-default login

gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com aiplatform.googleapis.com

## Deploy all A2A agents

./deploy_agents.sh

## Update A2A Agent Card host URLs

./update_agent_hosts.sh

## Print service URLs

./print_urls.sh

## Export service URLs

export VIBE_SCOUT_URL="PASTE_VIBE_SCOUT_URL"
export LOGISTICS_PILOT_URL="PASTE_LOGISTICS_PILOT_URL"
export BUDGET_ORACLE_URL="PASTE_BUDGET_ORACLE_URL"
export SPONSOR_MATCHMAKER_URL="PASTE_SPONSOR_MATCHMAKER_URL"
export RISK_ACCESSIBILITY_URL="PASTE_RISK_ACCESSIBILITY_URL"

## Run Mission Control locally

pip install -r requirements.txt
python mission_control/main.py

## Test an Agent Card

curl "$VIBE_SCOUT_URL/.well-known/agent.json"

## Clean up

gcloud run services delete a2a-vibe-scout --region "$REGION"
gcloud run services delete a2a-logistics-pilot --region "$REGION"
gcloud run services delete a2a-budget-oracle --region "$REGION"
gcloud run services delete a2a-sponsor-matchmaker --region "$REGION"
gcloud run services delete a2a-risk-accessibility --region "$REGION"
