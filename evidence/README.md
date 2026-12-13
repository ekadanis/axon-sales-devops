# Evidence

Semua bukti di folder ini dihasilkan oleh sistem yang berjalan, bukan mockup.

| Artefak | Dibuat oleh | Menunjukkan |
| --- | --- | --- |
| `screenshots/axon-*.png` | browser ke `http://127.0.0.1:8080` | dashboard tiga halaman |
| `screenshots/grafana-app.png` | Grafana | metrics aplikasi + panel log |
| `screenshots/grafana-infra.png` | Grafana | CPU/memory container, disk |
| `screenshots/alert-firing.png` | Prometheus | alert `DbDown` firing |
| `screenshots/incident-app-error.png` | browser saat DB mati | dampak ke pengguna |
| `alert-dbdown.json` | Prometheus API | status alert saat insiden |
| `prometheus-targets.json` | Prometheus API | semua target `up` |
| `ports.txt` | `ss -ltn` | hanya loopback yang terbuka |
| `health.txt` | `curl /healthz` | status health |
| `log-sample.json` | Loki API | log terkumpul |
| `ci/<sha>/` | `scripts/ci.sh` | test, gitleaks, semgrep, SBOM, trivy |
| `manifest.md` | `scripts/collect-evidence.sh` | ringkasan commit → image → health |

## Cara mereproduksi

```bash
make full
# buka http://127.0.0.1:8080 sekali agar metrik halaman terisi
./scripts/collect-evidence.sh
./scripts/ci.sh
```

Catatan: `ci.sh` melakukan build, scan, push ke registry lokal, lalu deploy image
dengan tag commit. Output scan tersimpan di `evidence/ci/<commit>/`.
