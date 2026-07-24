#!/usr/bin/env bash

set -uo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${REPO_ROOT}"

RED='\033[0;31m'
GRN='\033[0;32m'
YEL='\033[0;33m'
RST='\033[0m'

fail=0
pass=0

check() {
  local name="$1"
  shift
  if "$@"; then
    echo -e "${GRN}PASS${RST}  ${name}"
    pass=$((pass + 1))
  else
    echo -e "${RED}FAIL${RST}  ${name}"
    fail=$((fail + 1))
  fi
}

section() {
  echo
  echo -e "${YEL}== $1 ==${RST}"
}

service_is_running() {
  docker compose -p odoo_fashion ps --services --status running 2>/dev/null |
    grep -qx "$1"
}

volume_exists() {
  docker volume ls --format '{{.Name}}' | grep -qx "$1"
}

url_contains() {
  local url="$1"
  local pattern="$2"
  local response_file
  response_file="$(mktemp)"
  if ! curl -fsS --max-time 15 -o "${response_file}" "${url}"; then
    rm -f "${response_file}"
    return 1
  fi
  grep -Fq "${pattern}" "${response_file}"
  local result=$?
  rm -f "${response_file}"
  return "${result}"
}

no_legacy_mount() {
  ! docker compose -p odoo_fashion config 2>/dev/null |
    grep -Fq "/home/khoa/Company/odoo/"
}

frontend_css_is_valid() {
  local homepage_file css_file asset_path
  homepage_file="$(mktemp)"
  css_file="$(mktemp)"

  if ! curl -fsS --max-time 15 -o "${homepage_file}" http://localhost:8070/; then
    rm -f "${homepage_file}" "${css_file}"
    return 1
  fi
  asset_path="$(
    grep -oE 'href="[^"]+\.css[^"]*"' "${homepage_file}" |
      head -1 |
      cut -d'"' -f2
  )"
  if [ -z "${asset_path}" ] ||
     ! curl -fsS --max-time 30 -o "${css_file}" "http://localhost:8070${asset_path}"; then
    rm -f "${homepage_file}" "${css_file}"
    return 1
  fi

  grep -Fq "hero-mechanical.webp" "${css_file}" &&
    ! grep -Eq "CSS error message|css_error_message" "${css_file}"
  local result=$?
  rm -f "${homepage_file}" "${css_file}"
  return "${result}"
}

vehicle_theme_is_active() {
  docker compose -p odoo_fashion exec -T odoo \
    odoo shell -d fashion_store --no-http 2>/dev/null <<'PY' |
website = env.ref("website.default_website")
vehicle = env.ref("base.module_theme_vehicle")
print(website.theme_id == vehicle and vehicle.state == "installed")
PY
    grep -qx "True"
}

mechanical_product_assets_exist() {
  [ "$(
    find custom_addons/fashion_ecommerce/static/src/img/mechanical/products \
      -maxdepth 1 -type f -name '*.webp' | wc -l
  )" -eq 24 ]
}

mechanical_pdf_safe_product_assets_exist() {
  [ "$(
    find custom_addons/fashion_ecommerce/static/src/img/mechanical/products \
      -maxdepth 1 -type f -name '*.jpg' | wc -l
  )" -eq 24 ]
}

shop_renders_product_images() {
  [ "$(
    curl -fsS --max-time 15 http://localhost:8070/shop |
      grep -o '/web/image/product.product/[^"?]*' |
      sort -u |
      wc -l
  )" -ge 20 ]
}

section "Project files"
check "AGENTS.md" test -f AGENTS.md
check "feature list" test -f docs/FEATURE_LIST.json
check "progress log" test -f docs/PROGRESS.md
check "storefront manifest" test -f custom_addons/fashion_ecommerce/__manifest__.py
check "owned mechanical hero image" test -f \
  custom_addons/fashion_ecommerce/static/src/img/mechanical/hero-mechanical.webp
check "Tisoha logo assets" test -f \
  custom_addons/fashion_ecommerce/static/src/img/brand/tisoha-logo.png
check "Tisoha PDF report templates" test -f \
  custom_addons/fashion_ecommerce/report/tisoha_report_templates.xml
check "Tisoha PDF report styles" test -f \
  custom_addons/fashion_ecommerce/static/src/scss/report.scss
check "24 local mechanical product images" mechanical_product_assets_exist
check "24 PDF-safe mechanical product images" mechanical_pdf_safe_product_assets_exist
check "legacy AI module inactive" test ! -d custom_addons/fashion_ai_sales

section "Compose"
check "compose config valid" docker compose -p odoo_fashion config
check "Odoo running" service_is_running odoo
check "PostgreSQL running" service_is_running db
check "database volume exists" volume_exists odoo_fashion_db
check "filestore volume exists" volume_exists odoo_fashion_data
check "no legacy project mount" no_legacy_mount

section "Public storefront"
check "homepage reachable" curl -fsS -o /dev/null --max-time 15 http://localhost:8070/
check "shop reachable" curl -fsS -o /dev/null --max-time 15 http://localhost:8070/shop
check "product detail reachable" curl -fsS -o /dev/null --max-time 15 \
  http://localhost:8070/shop/tck-ct-001-bo-co-le-vong-mieng-14-chi-tiet-10
check "mechanical homepage copy present" url_contains http://localhost:8070/ "Thiết bị chuẩn"
check "Tisoha Mechanical brand present" url_contains http://localhost:8070/ "Tisoha Cơ Khí"
check "header wordmark present" url_contains http://localhost:8070/ "tm-header-wordmark"
check "landing category photography present" url_contains \
  http://localhost:8070/ "mechanical/categories/hand-tools.webp"
check "starter mechanical product present" url_contains \
  http://localhost:8070/shop "Bộ cờ lê vòng miệng"
check "shop renders product images" shop_renders_product_images
check "VND price present" url_contains http://localhost:8070/shop "₫"
check "frontend CSS and hero valid" frontend_css_is_valid
check "Vehicle theme active" vehicle_theme_is_active
check "chatbot absent" bash -c \
  "! curl -fsS --max-time 15 http://localhost:8070/ | grep -Fq 'fashion-ai-chatbot-root'"

section "Recent logs"
if docker compose -p odoo_fashion logs --tail=200 odoo 2>/dev/null |
  grep -E "Traceback \(most recent call last\)|CRITICAL|fashion_ecommerce.*ERROR" |
  grep -q .; then
  echo -e "${RED}FAIL${RST}  traceback/critical/module error found"
  fail=$((fail + 1))
else
  echo -e "${GRN}PASS${RST}  no traceback/critical/module error"
  pass=$((pass + 1))
fi

section "Repository"
git status --short || true

echo
echo -e "Passed: ${GRN}${pass}${RST}  Failed: ${RED}${fail}${RST}"
exit "${fail}"
