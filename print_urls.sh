#!/usr/bin/env bash
set -euo pipefail

REGION="${REGION:-us-central1}"

for service in \
  a2a-vibe-scout \
  a2a-logistics-pilot \
  a2a-budget-oracle \
  a2a-sponsor-matchmaker \
  a2a-risk-accessibility
do
  url=$(gcloud run services describe "$service" --region "$REGION" --format='value(status.url)')
  echo "$service=$url"
done
