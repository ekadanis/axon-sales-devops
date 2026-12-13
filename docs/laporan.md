# Laporan Tugas — Axon Sales DevOps Platform

**Nama:** Eka Danis Saputri
**Mata kuliah:** DevOps / DevSecOps
**Tanggal:** 13 Desember 2026
**Repo:** `~/Documents/tugas/axon-sales-devops`

## 1. Ringkasan eksekutif

Proyek ini mengubah studi kasus BI "Axon Sales" menjadi aplikasi yang dijalankan
sebagai service: dashboard Streamlit di atas database MySQL `classicmodels`,
di belakang nginx, dengan log terpusat, metrics, alert, dan pipeline yang
menghasilkan image bertag commit. Penilaian tugas menekankan **rantai**
plan → code → build → test → release → deploy → operate → monitor, sehingga
setiap tahap meninggalkan evidence yang dapat ditelusuri.

## 2. Latar belakang dan tujuan

Materi Axon Sales aslinya berupa file SQL, `.pbix`, dan presentasi. Power BI
Desktop tidak dapat dijalankan/di-host pada host Linux dan tidak dapat
diinstrumentasi untuk monitoring, sehingga dashboard dibangun ulang sebagai
aplikasi web yang setara secara fungsional. Tujuannya bukan menyalin visual,
melainkan memperoleh service nyata yang dapat menjalani seluruh siklus DevOps.

Tujuan:

1. Dashboard tiga halaman (Home, Products, Sales) dengan data 2003–2005.
2. Stack reproducible dengan satu perintah.
3. Log aplikasi/proxy terkumpul dan dapat dicari.
4. Metrics aplikasi, container, dan host tersedia di Grafana.
5. Minimal satu alert terbukti menyala.
6. Image dibangun, dipindai, diberi SBOM, dan dideploy dengan tag commit.

## 3. Dataset

Database `classicmodels` (8 tabel): customers 122, orders 326, orderdetails
2.996, products 110, payments 273, employees 23, offices 7, productlines 7.
Total sales **$9.604.190,61**, 105.516 unit. Rentang order 2003–2005.

## 4. Arsitektur

```
browser → nginx :8080 → Streamlit :8501 → MySQL (read-only user)
                │            └ exporter :9102 (/metrics, /healthz)
                │
                ├→ Prometheus ← cAdvisor, node-exporter, nginx-exporter
                └→ Fluent Bit → Loki → Grafana
Gitea/act_runner (opsional) → registry :5000 → deploy compose
```

Semua port host terikat `127.0.0.1`. Jaringan Docker dipisah: `edge`, `app-net`,
`db-net`, `obs-net`, `ci-net`.

## 5. Implementasi per tahap

### 5.1 Plan

- Rancangan: `docs/superpowers/specs/2026-12-13-axon-sales-devops-design.md`
  (di repo materi) dan `docs/` proyek.
- Risiko utama: Power BI tidak hostable, waktu, resource, setup CI.
- Keputusan: Streamlit, MySQL read-only, Gitea/act_runner dengan fallback
  pipeline lokal.

### 5.2 Code

- Repo tunggal berisi app, data, deploy, observability, security, docs.
- Unit test query: 18 test (total sales, filter, non-ASCII, kontrak data).
- Secret tidak masuk repo (`.env`, `.gitignore`); user DB aplikasi hanya SELECT.

### 5.3 Build

- `app/Dockerfile` multi-stage, base `python:3.12-slim`, user non-root uid 10001,
  `cap_drop: ALL`, `read_only`, tmpfs, healthcheck ke `/healthz`.
- Image diberi tag commit SHA; tidak memakai `latest` untuk deploy.

### 5.4 Test dan assurance

- `pytest`: lihat `evidence/ci/<sha>/pipeline.log`.
- Gitleaks: `evidence/ci/<sha>/gitleaks.json`.
- Semgrep: `evidence/ci/<sha>/semgrep.sarif`.
- SBOM CycloneDX: `evidence/ci/<sha>/sbom.cdx.json`.
- Trivy: `evidence/ci/<sha>/trivy.json`.

### 5.5 Release dan deploy

- Push ke registry lokal `127.0.0.1:5000/axon-sales:<sha>`.
- Deploy memakai image dari registry, bukan build ulang, agar artefak yang diuji
  sama dengan yang dijalankan.
- Digest/image id dicatat pada `evidence/manifest.md`.

### 5.6 Operate

- Log container dikirim Fluent Bit ke Loki dan dibaca Grafana.
- Panel log tersedia di dashboard Grafana "Axon — Application" (label `job="fluent-bit"`).
- Retensi 7 hari diatur compactor Loki.

### 5.7 Monitor

Metrik aplikasi: `axon_page_views_total`, `axon_query_duration_seconds`,
`axon_query_errors_total`, `axon_db_up`. Metrik infrastruktur: cAdvisor
(CPU/memory per container), node-exporter (disk), nginx-exporter.

Alert: `AppDown`, `DbDown`, `HighQueryErrorRate`, `SlowQueryP95`,
`DiskAlmostFull`.

### 5.8 Learn

Simulasi insiden: hentikan database atau cabut grant user aplikasi; alert
`DbDown`/error rate menyala; langkah respons dan pemulihan dicatat di
`docs/incident-2026-12-13.md`.

## 6. Dashboard

| Halaman | Isi |
| --- | --- |
| Home | KPI sales/order/customer/unit, filter tahun & negara, top 5 negara, customer per negara/benua, sales per tahun |
| Products | sales per product line, top vendor, order per bulan/tahun, tabel 20 produk |
| Sales | tabel YoY, MoM, QoQ, grafik sales per tahun |

Catatan: database tidak memiliki komponen biaya, sehingga dashboard menampilkan
**revenue**, bukan profit. Perbedaan dengan PBIX asli dicatat sebagai keterbatasan.

## 7. Keamanan

- Container aplikasi non-root, read-only root filesystem, `cap_drop: ALL`,
  `no-new-privileges`, limit CPU/memory.
- DB tidak dipublish ke host; user aplikasi hanya `SELECT`.
- Secret lewat `.env`, tidak tracked; rotasi didokumentasikan.
- Gate: Gitleaks, Semgrep, Trivy HIGH/CRITICAL, SBOM.
- Header keamanan di nginx; hanya nginx, Grafana, Prometheus, Gitea, registry
  yang bind ke loopback.

## 8. Hasil pengujian

| Uji | Hasil | Bukti |
| --- | --- | --- |
| Unit test | 18 passed | `evidence/ci/<sha>/pipeline.log` |
| Trivy image | 0 HIGH/CRITICAL (setelah upgrade base + dependency) | `evidence/ci/<sha>/trivy.json` |
| Health dashboard | PASS | `curl /healthz` |
| Prometheus targets | semua up | `evidence/prometheus-targets.json` |
| Log masuk | > 0 baris | `evidence/log-count.txt` |
| Alert | `DbDown` firing saat DB dimatikan, resolved setelah pulih | `evidence/alert-dbdown.json`, `evidence/screenshots/alert-firing.png` |
| Restore | 122 customers | `backups/`, output `restore-test.sh` |
| Bind address | loopback | `evidence/ports.txt` |
| Log | stream Loki tersedia | `evidence/log-sample.json` |

## 9. Keterbatasan dan residual risk

1. Power BI tidak dijalankan; dashboard adalah aplikasi web ekuivalen.
2. Tidak ada Keycloak/IAM; akses dashboard terbuka di loopback.
3. Tidak ada DAST/Falco; deteksi runtime terbatas pada metrics/log/alert.
4. Grafana memakai user log DB yang sama (belum read-only terpisah).
5. Setup Gitea/act_runner bersifat manual; reproducibility terjamin untuk
   runtime stack, bukan state CI.
6. Data statis 2003–2005; tidak ada real-time ingestion.
7. Tidak ada TLS karena demo lokal; produksi memerlukan reverse proxy TLS.

## 10. Kesimpulan

Rantai plan → code → build → test → release → deploy → operate → monitor
terpenuhi dengan evidence yang dapat ditelusuri dari commit ke image digest,
deployment, log, metric, dan alert. Keterbatasan dinyatakan eksplisit dan
menjadi dasar perbaikan berikutnya.

## Lampiran

- `evidence/manifest.md`
- `docs/runbook.md`
- `docs/incident-2026-12-13.md`
- `observability/`
- `scripts/`
