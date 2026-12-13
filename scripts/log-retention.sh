#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
set -a
. ./.env
set +a
docker exec -e PGPASSWORD="$LOG_DB_PASSWORD" axon-logdb \
  psql -U logs -d logs -c "DELETE FROM logs WHERE time < now() - interval '7 days';"
