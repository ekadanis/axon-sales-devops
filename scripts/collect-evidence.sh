#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
set -a
. ./.env
set +a

SHA="$(git rev-parse --short HEAD)"
mkdir -p evidence
MAN="evidence/manifest.md"
TS="$(date -Iseconds)"

{
  echo "# Evidence manifest"
  echo
  echo "Dibuat: $TS"
  echo
  echo "| Item | Nilai |"
  echo "| --- | --- |"
  echo "| Commit | $SHA |"
  echo "| Image lokal | $(docker image inspect --format '{{.Id}}' axon-sales:local 2>/dev/null || echo '-') |"
  echo "| Image terdeploy | $(docker inspect --format '{{.State.Status}} / {{.Config.Image}}' axon-app 2>/dev/null || echo '-') |"
  echo "| Dashboard health | $(curl -sf http://127.0.0.1:8080/healthz >/dev/null && echo PASS || echo FAIL) |"
  echo "| Prometheus target down | $(python3 -c 'import json,urllib.request; d=json.load(urllib.request.urlopen("http://127.0.0.1:9090/api/v1/targets")); print(sum(1 for t in d["data"]["activeTargets"] if t["health"]!="up"))' 2>/dev/null || echo '-') |"
  echo "| Log streams | $(python3 -c 'import json,urllib.parse,urllib.request; q=urllib.parse.quote(chr(123)+chr(34)+"job"+chr(34)+"="+chr(34)+"fluent-bit"+chr(34)+chr(125)); d=json.load(urllib.request.urlopen("http://127.0.0.1:3100/loki/api/v1/query_range?query="+q+"&limit=1")); print(len(d["data"]["result"]))' 2>/dev/null || echo '-') |"
  echo
  echo "## File"
  find evidence -maxdepth 3 -type f | sort | sed 's/^/- /'
} > "$MAN"

echo "manifest: $MAN"
