#!/usr/bin/env bash
set -eu
export HOME=/Users/qainadigital
export PATH=/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin
export GITLAB_HOST=git.inadigital.co.id
exec /usr/bin/python3 /Users/qainadigital/qa_skills_collection_trigger.py --dashboard /Users/qainadigital/qa_skills_collection_dashboard.json "$@"
