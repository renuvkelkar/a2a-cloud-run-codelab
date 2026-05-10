#!/usr/bin/env bash
set -euo pipefail

PROJECT_ID="${PROJECT_ID:?Set PROJECT_ID first}"
REGION="${REGION:-us-central1}"

gcloud config set project "$PROJECT_ID"

gcloud services enable run.googleapis.com cloudbuild.googleapis.com aiplatform.googleapis.com

deploy_agent () {
  local service_name="$1"
  local source_dir="$2"

  echo "Deploying $service_name from $source_dir"

  gcloud run deploy "$service_name" \
    --source "$source_dir" \
    --region "$REGION" \
    --allow-unauthenticated \
    --set-env-vars GOOGLE_GENAI_USE_VERTEXAI=TRUE \
    --set-env-vars GOOGLE_CLOUD_PROJECT="$PROJECT_ID" \
    --set-env-vars GOOGLE_CLOUD_LOCATION="$REGION"
}

deploy_agent "a2a-vibe-scout" "agents/vibe_scout"
deploy_agent "a2a-logistics-pilot" "agents/logistics_pilot"
deploy_agent "a2a-budget-oracle" "agents/budget_oracle"
deploy_agent "a2a-sponsor-matchmaker" "agents/sponsor_matchmaker"
deploy_agent "a2a-risk-accessibility" "agents/risk_accessibility"

echo "Done. Get service URLs with:"
echo "gcloud run services list --region $REGION"
