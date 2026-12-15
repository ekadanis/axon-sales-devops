# Presentasi — Axon Sales DevOps Platform

Deck: `docs/Axon-Sales-DevOps.pptx` (15 slide, 16:9, ada naskah di speaker notes).
PDF: `docs/Axon-Sales-DevOps.pdf`.

Kerangka menjawab catatan dosen: **"Rantai mulai plan, code sampai operate. Apa
saja yang Anda lakukan. Hintnya ada di Bab 1."** Karena itu deck disusun satu
slide per tahap dengan pola **Yang saya lakukan → Bukti**.

| # | Slide | Inti |
| --- | --- | --- |
| 1 | Judul | Dari Plan sampai Operate: apa yang saya lakukan |
| 2 | Rantai, bukan hanya hasil akhir | Kutipan catatan dosen, diagram 8 tahap Bab 1, evidence & feedback |
| 3 | Konteks | Axon Sales BI + keputusan Power BI → Streamlit + angka data |
| 4 | Satu repo, delapan komponen | Arsitektur service dan port loopback |
| 5 | PLAN | Tujuan, trade-off Streamlit vs Metabase vs Grafana, risiko, scope MVP |
| 6 | CODE | Modul, query berparameter, 18 unit test, secret & DB read-only |
| 7 | BUILD | Dockerfile multi-stage, non-root 10001, read-only, cap_drop, healthcheck |
| 8 | TEST & ASSURE | Gate pytest/Gitleaks/Semgrep/Trivy/SBOM; temuan CVE → 0 HIGH/CRITICAL |
| 9 | RELEASE | Tag commit, registry :5000, digest, SBOM, manifest |
| 10 | DEPLOY | Compose satu perintah, clone bersih, port loopback, backup/restore |
| 11 | OPERATE | Fluent Bit → Loki → panel log Grafana; LogQL; retensi 7 hari |
| 12 | MONITOR | Metrics app/infra, 5 alert rule, 2 dashboard, target 5/5 up |
| 13 | LEARN | Simulasi DB mati → DbDown firing → respons → postmortem |
| 14 | Peta bukti | Tabel tahap → yang dilakukan → file bukti |
| 15 | Kesimpulan | Rantai terbukti, batas jujur, rencana perbaikan |

## Tips saat presentasi

- Mulai dari slide 2: tegaskan bahwa yang dinilai adalah rantai, bukan screenshot akhir.
- Di tiap slide tahap, sebut satu tindakan konkret lalu tunjuk file buktinya.
- Saat demo, urutan: dashboard (8080) → Grafana (3000) → Prometheus `/alerts`
  → `evidence/manifest.md` → `evidence/ci/<sha>/pipeline.log`.
- Kalau ditanya "mana bukti gate-nya?", buka `evidence/ci/0596f50/`:
  `pipeline.log`, `gitleaks.json`, `semgrep.sarif`, `trivy.json`, `sbom.cdx.json`.
- Kalau ditanya "mana bukti insiden?", buka `evidence/screenshots/alert-firing.png`
  dan `evidence/alert-dbdown.json`.
- Tutup dengan slide 15: sebutkan keterbatasan (tanpa IAM/TLS/DAST) dan rencana
  perbaikan, agar terlihat jujur dan tahu langkah berikutnya.
