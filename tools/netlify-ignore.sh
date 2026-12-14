#!/usr/bin/env bash
# Netlify "ignore" check (Dr. Ehsan approved Dec 13, 2026).
# Free plan = 300 credits/month and every production deploy costs 15, so:
#   exit 0 = skip this deploy, exit 1 = deploy.
# 1. "[deploy now]" in the latest commit message always deploys (urgent fixes).
# 2. Otherwise the live site only updates on Sundays (America/Chicago).
# 3. Even on Sunday, skip if nothing in dist/ changed except dist/social/ (post pictures).
msg="$(git log -1 --pretty=%B 2>/dev/null)"
case "$msg" in *"[deploy now]"*) echo "deploy: [deploy now]"; exit 1;; esac
if [ "$(TZ=America/Chicago date +%u)" != "7" ]; then
  echo "skip: weekday — site goes live on Sundays"; exit 0
fi
if [ -z "$CACHED_COMMIT_REF" ] || [ -z "$COMMIT_REF" ]; then echo "deploy: no previous build ref"; exit 1; fi
changed="$(git diff --name-only "$CACHED_COMMIT_REF" "$COMMIT_REF" -- dist 2>/dev/null)" || { echo "deploy: diff failed"; exit 1; }
site="$(printf '%s\n' "$changed" | grep -v '^dist/social/' | grep -v '^$')"
if [ -z "$site" ]; then echo "skip: only social pictures changed"; exit 0; fi
echo "deploy: Sunday with site changes"; exit 1
