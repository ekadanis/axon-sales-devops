# Runbook — Axon Sales DevOps Platform

## 1. Start dan stop

```bash
make up        # runtime inti: db, app, proxy
make obs       # prometheus, grafana, exporters
make logging   # logdb, fluent-bit
make full      # semua di atas
make down      # hentikan semua
```

Semua port publik terikat ke `127.0.0.1`:

| Service | URL |
| --- | --- |
| Dashboard | http://127.0.0.1:8080 |
| Grafana | http://127.0.0.1:3000 |
| Prometheus | http://127.0.0.1:9090 |
| Gitea | http://127.0.0.1:3001 |
| Registry | http://127.0.0.1:5000 |

## 2. Verifikasi

```bash
./scripts/verify-stack.sh
```

Script memeriksa health dashboard, Prometheus, Grafana, target up, jumlah log,
dan memastikan tidak ada port yang terbuka ke non-loopback.

## 3. Health dan metrik

- `GET http://127.0.0.1:8080/healthz` → diteruskan ke exporter; 200 hanya bila DB hidup.
- `GET http://<app>:9102/metrics` → metrik Prometheus (internal).
- Alert ada di `observability/prometheus/rules.yml`; lihat status di
  `http://127.0.0.1:9090/alerts`.

## 4. Log

Log container dikirim Fluent Bit ke PostgreSQL (`axon-logdb`, tabel `logs`).
Cek jumlah dan contoh:

```bash
docker exec axon-logdb psql -U logs -d logs -c "select count(*) from logs;"
docker exec axon-logdb psql -U logs -d logs -c \
  "select time, left(log,120) from logs order by time desc limit 10;"
```

Retensi 7 hari:

```bash
make retention
```

Pasang di cron harian bila perlu:

```
15 2 * * * cd /home/danis/Documents/tugas/axon-sales-devops && ./scripts/log-retention.sh
```

## 5. Backup dan restore

```bash
./scripts/backup.sh            # backups/classicmodels-<stamp>.sql + sha256
./scripts/restore-test.sh      # restore ke DB sementara, verifikasi 122 customers
```

Backup tidak boleh disimpan di dalam image atau repositori publik.

## 6. Deploy versi baru

```bash
./scripts/ci.sh                # test -> scan -> build -> sbom -> trivy -> push -> deploy
```

`ci.sh` menandai image dengan commit SHA. Deploy memakai image dari registry
lokal agar artefak yang diuji sama dengan yang dijalankan.

## 7. Alert dan insiden

| Alert | Arti | Tindakan |
| --- | --- | --- |
| `AppDown` | target `app:9102` mati | cek `docker ps`, `docker logs axon-app`, restart |
| `DbDown` | app tidak bisa `SELECT 1` | cek `axon-db`, healthcheck, disk |
| `HighQueryErrorRate` | query dashboard gagal | lihat log app, cek grant/read-only DB |
| `SlowQueryP95` | query > 1 detik | cek beban DB, index, cache |
| `DiskAlmostFull` | disk host < 10% | bersihkan image/volume, rotasi log |

## 8. Rotasi secret

1. Buat nilai baru, perbarui `.env` (jangan commit).
2. `make down && make full` (DB password berubah perlu recreate volume atau
   `ALTER USER`; untuk lab, recreate volume dengan data init).
3. Catat waktu rotasi di `evidence/manifest.md`.

## 9. Troubleshooting

| Gejala | Penyebab | Tindakan |
| --- | --- | --- |
| Dashboard 502 | app belum siap | `docker logs axon-app`, tunggu health |
| Grafana `No data` | target down / uid datasource salah | cek Prometheus targets |
| Log kosong | Fluent Bit belum mount socket log | cek `docker logs axon-fluent-bit` |
| `permission denied` docker socket | user bukan anggota grup docker | login ulang, jangan `chmod 666` |
| DB init gagal | volume lama menyimpan data setengah jadi | `down -v` lalu `up` (destruktif) |
