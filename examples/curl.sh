#!/usr/bin/env bash
# Zillow API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Zillow API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search "Austin, TX"
#   bash examples/curl.sh property_detail "<home url>" # search 结果里的 url / the url from a search result
#   bash examples/curl.sh zip_search 78701             # 美国邮编 / a US ZIP code
#   bash examples/curl.sh agents TX                    # 州缩写 / a state code
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|property_detail|zip_search|agents> <value>"}
value=${2:?"value: a city, a home url, a ZIP code or a state code"}

case "$action" in
  search | agents) params="{\"keyword\":\"$value\"}" ;;
  property_detail) params="{\"url\":\"$value\"}" ;;
  zip_search)      params="{\"zip\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, property_detail, zip_search or agents)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"zillow\",\"action\":\"$action\",\"params\":$params}"
echo
