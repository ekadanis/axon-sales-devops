# Presentasi — Axon Sales DevOps Platform

**Durasi:** 10–12 menit + demo
**Audiens:** dosen pengampu DevOps/DevSecOps

## Slide 1 — Judul

**Axon Sales: dari Dashboard BI menjadi Service yang Teramati**

Nama · NRP · Mata kuliah · Tanggal

> Naskah: "Tugas ini bukan hanya membuat dashboard. Saya mengambil studi kasus
> Axon Sales lalu menjalankannya sebagai service dan menunjukkan seluruh rantai
> DevOps dari plan sampai monitor."

## Slide 2 — Masalah dan tujuan

- Data Axon Sales tersedia sebagai SQL + Power BI, tetapi Power BI tidak bisa
  di-host/dimonitor di Linux.
- Tugas menilai rantai plan → code → build → test → release → deploy → operate.
- Tujuan: service nyata, reproducible, aman, punya log dan metrics.

> Naskah: "Power BI adalah alat visual, bukan service yang bisa saya operasikan.
> Karena itu dashboard saya bangun ulang sebagai aplikasi web yang setara."

## Slide 3 — Dataset dan dashboard

- `classicmodels`: 8 tabel, 122 customer, 326 order, 2.996 order detail.
- Total sales $9.604.190,61; 105.516 unit; periode 2003–2005.
- Tiga halaman: Home, Products, Sales (YoY/MoM/QoQ).

> Tampilkan screenshot Home. Sebutkan angka KPI yang sama dengan dashboard asli.

## Slide 4 — Arsitektur

Diagram: nginx → Streamlit → MySQL; exporter → Prometheus; Fluent Bit → log DB;
Grafana; registry/Gitea.

- Semua port loopback; DB tidak dipublish.
- Jaringan dipisah: edge, app, db, observability.

## Slide 5 — Plan dan code

- Rancangan + risiko + keputusan (Streamlit, read-only DB).
- Repo tunggal; unit test 18; secret tidak masuk repo.
- Evidence: `docs/`, `app/tests/`, commit history.

## Slide 6 — Build dan test

- Dockerfile multi-stage, non-root, read-only, cap_drop.
- Gate: pytest → Gitleaks → Semgrep → Trivy → SBOM.
- Evidence: `evidence/ci/<sha>/`.

## Slide 7 — Release dan deploy

- Image tag commit SHA, push ke registry lokal.
- Deploy memakai image dari registry (bukan build ulang).
- Digest dicatat di manifest.

## Slide 8 — Operate: log terpusat

- Fluent Bit membaca log Docker → PostgreSQL.
- Panel log di Grafana; pencarian keyword.
- Retensi 7 hari.

> Demo: buka panel log, cari "axon" atau "error".

## Slide 9 — Monitor: metrics dan alert

- App: page views, p95 query, error rate, DB up.
- Infra: CPU/memory container, disk.
- Alert: AppDown, DbDown, error rate, slow query, disk.

> Demo: buka Grafana, tunjukkan panel; buka Prometheus `/alerts`.

## Slide 10 — Keamanan dan gate

- Non-root, read-only, cap_drop, no-new-privileges.
- DB user hanya SELECT; secret di `.env`.
- Trivy gagal pada HIGH/CRITICAL; Gitleaks; Semgrep; SBOM.

## Slide 11 — Insiden dan pembelajaran

- Simulasi: DB dimatikan / grant dicabut.
- Alert menyala; langkah respons; pemulihan; postmortem.
- Perbaikan: runbook, alert threshold, retensi log.

## Slide 12 — Kesimpulan dan residual risk

- Rantai terbukti dengan evidence yang tertaut commit → digest → deploy → log →
  metric → alert.
- Keterbatasan: tanpa IAM/TLS/DAST, data statis, setup CI manual.
- Rekomendasi: Keycloak, TLS, DAST, alertmanager, backup otomatis.

> Naskah penutup: "Yang saya nilai bukan hanya dashboard di ujung kanan, tetapi
> bagaimana dashboard itu dibangun, diuji, dirilis, dijalankan, dan dipantau."
