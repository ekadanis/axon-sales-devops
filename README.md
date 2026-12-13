# Axon Sales DevOps Platform

Dashboard penjualan **Axon Classic Cars** yang dijalankan sebagai service
terkontainerisasi, lengkap dengan logging terpusat, metrics, alert, dan pipeline
dengan security gate.

## Prasyarat

- Docker Engine + Compose v2
- `make`, `curl`, `openssl`

## Mulai cepat

```bash
cp .env.example .env      # isi password
make up                   # db + app + nginx
curl -f http://127.0.0.1:8080/_stcore/health
```

Dashboard: <http://127.0.0.1:8080>

## Port (semua loopback)

| Service | Port |
| --- | --- |
| Dashboard (nginx) | 8080 |
| Grafana | 3000 |
| Prometheus | 9090 |
| Loki | 3100 |
| Gitea | 3001 |
| Registry | 5000 |

## Struktur

- `app/` — dashboard Streamlit, query, metrics/health exporter
- `db/init/` — dump `classicmodels` + grant read-only
- `deploy/` — compose, nginx, env
- `observability/` — Prometheus, Grafana, Fluent Bit, Loki
- `security/` — konfigurasi Trivy/Gitleaks/Semgrep
- `ci/` — workflow Gitea Actions
- `scripts/` — bootstrap, verifikasi, backup, evidence
- `docs/` — rencana, runbook, laporan, presentasi
- `evidence/` — manifest dan report

## Perintah

```bash
make up        # jalankan stack inti
make obs       # jalankan observability
make logs      # jalankan logging
make test      # unit test
make scan      # security scan
make down      # hentikan semua
make evidence  # kumpulkan evidence
```
