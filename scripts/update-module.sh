#!/usr/bin/env bash
# update-module.sh — install or upgrade a custom module in the running
# odoo_fashion stack.
#
# Usage:
#   ./scripts/update-module.sh <module_name> [--install]
#
# Examples:
#   ./scripts/update-module.sh fashion_ai_sales             # upgrade only
#   ./scripts/update-module.sh fashion_ai_sales --install   # install on first run

set -eu

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${REPO_ROOT}"

MODULE="${1:-}"
INSTALL_FLAG="${2:-}"

if [ -z "${MODULE}" ]; then
  echo "Usage: $0 <module_name> [--install]" >&2
  exit 2
fi

ADDONS_PATH="/mnt/custom_addons"

echo ">> Updating module '${MODULE}' in odoo_fashion stack"

if [ "${INSTALL_FLAG}" = "--install" ]; then
  docker compose -p odoo_fashion exec -T odoo \
    odoo -d fashion_ai_sales \
         --addons-path="${ADDONS_PATH}" \
         -i "${MODULE}" \
         --stop-after-init \
         --no-http
else
  docker compose -p odoo_fashion exec -T odoo \
    odoo -d fashion_ai_sales \
         --addons-path="${ADDONS_PATH}" \
         -u "${MODULE}" \
         --stop-after-init \
         --no-http
fi