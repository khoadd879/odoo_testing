#!/usr/bin/env bash
# agent_check.sh — mandatory self-check before claiming a feature done.
#
# Exits non-zero on the first failed check so it can be used in CI or
# by an agent to gate "done".

set -u

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${REPO_ROOT}"

RED='\033[0;31m'
GRN='\033[0;32m'
YEL='\033[0;33m'
RST='\033[0m'

fail=0
pass=0

check() {
  local name="$1"; shift
  if "$@"; then
    echo -e "${GRN}PASS${RST}  ${name}"
    pass=$((pass+1))
  else
    echo -e "${RED}FAIL${RST}  ${name}"
    fail=$((fail+1))
  fi
}

section() {
  echo
  echo -e "${YEL}== $1 ==${RST}"
}

# 1. Harness files exist
section "Harness files"
check "AGENTS.md present"            test -f AGENTS.md
check "docs/PROGRESS.md present"     test -f docs/PROGRESS.md
check "docs/FEATURE_LIST.json"       test -f docs/FEATURE_LIST.json
check "docs/PROJECT_BRIEF.md"        test -f docs/PROJECT_BRIEF.md
check "docs/BUSINESS_FLOW.md"        test -f docs/BUSINESS_FLOW.md
check "docs/ODOO_ARCHITECTURE.md"    test -f docs/ODOO_ARCHITECTURE.md
check "docs/CHATBOT_BEHAVIOR.md"     test -f docs/CHATBOT_BEHAVIOR.md
check "docs/CRM_LEAD_SCHEMA.md"      test -f docs/CRM_LEAD_SCHEMA.md
check "docs/VERIFICATION.md"         test -f docs/VERIFICATION.md
check "scripts/update-module.sh"     test -x scripts/update-module.sh

# 2. Compose stack (own project only)
section "Compose stack (project=odoo_fashion)"
check "docker compose config valid"  docker compose -p odoo_fashion config >/dev/null 2>&1
check "Odoo container running"       docker compose -p odoo_fashion ps --services --status running 2>/dev/null | grep -qx odoo
check "DB container running"         docker compose -p odoo_fashion ps --services --status running 2>/dev/null | grep -qx db

# 3. Odoo reachable
section "Odoo reachability"
check "http://localhost:8070/web/database/manager reachable" \
  curl -fsS -o /dev/null --max-time 5 http://localhost:8070/web/database/manager

# 4. Logs: no recent traceback
section "Odoo logs (last 200 lines)"
if docker compose -p odoo_fashion logs --tail=200 odoo 2>/dev/null \
   | grep -E "Traceback \(most recent call last\)|CRITICAL" \
   | grep -v "werkzeug" \
   | grep -q .; then
  echo -e "${RED}FAIL${RST}  Traceback or CRITICAL line in recent Odoo logs"
  fail=$((fail+1))
else
  echo -e "${GRN}PASS${RST}  No traceback/CRITICAL in recent Odoo logs"
  pass=$((pass+1))
fi

# 5. Isolation: legacy project untouched
section "Isolation"
check "legacy odoo-document-ai still running" \
  docker ps --format '{{.Names}}' | grep -qx odoo-document-ai
if docker network ls --format '{{.Name}}' | grep -qx odoo_default; then
  echo -e "${GRN}PASS${RST}  legacy odoo_default network still exists"
  pass=$((pass+1))
else
  echo -e "${RED}FAIL${RST}  legacy odoo_default network missing"
  fail=$((fail+1))
fi
if [ ! -d /home/khoa/Company/odoo ] || [ -f /home/khoa/Company/odoo/docker-compose.yml ]; then
  echo -e "${GRN}PASS${RST}  legacy project folder still intact"
  pass=$((pass+1))
else
  echo -e "${RED}FAIL${RST}  legacy project folder missing"
  fail=$((fail+1))
fi

# 6. Repo state
section "Repo state"
if command -v git >/dev/null 2>&1; then
  if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    echo -e "${YEL}INFO${RST}  inside git repo"
    git status --short || true
  else
    echo -e "${YEL}INFO${RST}  not a git repo (acceptable for bootstrap)"
  fi
fi

echo
echo -e "Passed: ${GRN}${pass}${RST}  Failed: ${RED}${fail}${RST}"
exit "${fail}"