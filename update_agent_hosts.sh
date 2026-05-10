#!/usr/bin/env bash
set -euo pipefail

PROJECT_ID="${PROJECT_ID:?Set PROJECT_ID first}"
REGION="${REGION:-us-central1}"

update_host () {
local service_name="$1"
local url

url=$(gcloud run services describe "$service_name" --region "$REGION" --format='value(status.url)')

echo "Updating $service_name A2A_HOST=$url"

gcloud run services update "$service_name" 
--region "$REGION" 
--set-env-vars A2A_HOST="$url" 
--set-env-vars GOOGLE_GENAI_USE_VERTEXAI=TRUE 
--set-env-vars GOOGLE_CLOUD_PROJECT="$PROJECT_ID" 
--set-env-vars GOOGLE_CLOUD_LOCATION="$REGION"
}

update_host "a2a-vibe-scout"
update_host "a2a-logistics-pilot"
update_host "a2a-budget-oracle"
update_host "a2a-sponsor-matchmaker"
update_host "a2a-risk-accessibility"
