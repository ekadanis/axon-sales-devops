"""Bangun deck presentasi dari evidence yang sudah ada."""
from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / "evidence" / "screenshots"
OUT = ROOT / "docs" / "Axon-Sales-DevOps.pptx"

NAVY = RGBColor(0x1F, 0x4E, 0x79)
GREEN = RGBColor(0x2E, 0x8B, 0x57)
DARK = RGBColor(0x1F, 0x29, 0x33)
GREY = RGBColor(0x5B, 0x67, 0x73)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT = RGBColor(0xF4, 0xF6, 0xF8)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)


def bg(slide, color=WHITE):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_title(slide, text: str, subtitle: str | None = None):
    box = slide.shapes.add_textbox(Inches(0.7), Inches(0.45), Inches(11.9), Inches(0.9))
    p = box.text_frame.paragraphs[0]
    p.text = text
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = NAVY
    if subtitle:
        sb = slide.shapes.add_textbox(Inches(0.72), Inches(1.25), Inches(11.9), Inches(0.5))
        sp = sb.text_frame.paragraphs[0]
        sp.text = subtitle
        sp.font.size = Pt(15)
        sp.font.color.rgb = GREY


def bullets(slide, items: list[str], left=0.8, top=1.9, width=6.2, size=17):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(5.1))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.size = Pt(size)
        p.font.color.rgb = DARK
        p.space_after = Pt(8)
        if not item.startswith(" "):
            p.level = 0


def image(slide, name: str, left=7.0, top=1.8, width=5.8):
    path = SHOTS / name
    if not path.exists():
        return
    slide.shapes.add_picture(str(path), Inches(left), Inches(top), width=Inches(width))


def notes(slide, text: str):
    slide.notes_slide.notes_text_frame.text = text


def new_slide(title: str, subtitle: str | None = None):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    bar = s.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.333), Inches(0.18))
    bar.fill.solid()
    bar.fill.fore_color.rgb = GREEN
    bar.line.fill.background()
    add_title(s, title, subtitle)
    return s


# 1. Judul
s = prs.slides.add_slide(prs.slide_layouts[6])
bg(s, NAVY)
t = s.shapes.add_textbox(Inches(0.9), Inches(2.2), Inches(11.5), Inches(1.4))
p = t.text_frame.paragraphs[0]
p.text = "Axon Sales: dari Dashboard BI\nmenjadi Service yang Teramati"
p.font.size = Pt(40)
p.font.bold = True
p.font.color.rgb = WHITE
st = s.shapes.add_textbox(Inches(0.95), Inches(4.1), Inches(11.0), Inches(1.5))
sp = st.text_frame.paragraphs[0]
sp.text = "Tugas DevOps / DevSecOps — Eka Danis Saputri\n13 Desember 2026"
sp.font.size = Pt(18)
sp.font.color.rgb = RGBColor(0xD9, 0xE2, 0xF3)
notes(s, "Tugas ini bukan hanya membuat dashboard. Saya mengambil studi kasus Axon Sales, "
         "menjalankannya sebagai service, lalu menunjukkan rantai plan sampai monitor.")

# 2. Masalah
s = new_slide("Masalah dan tujuan")
bullets(s, [
    "Data Axon Sales tersedia sebagai SQL + Power BI.",
    "Power BI Desktop tidak bisa di-host atau dimonitor di Linux.",
    "Dosen menilai rantai: plan → code → build → test → release → deploy → operate.",
    "Tujuan: service nyata, reproducible, aman, punya log dan metrics.",
])
notes(s, "Power BI adalah alat visual, bukan service yang bisa saya operasikan. "
         "Karena itu dashboard dibangun ulang sebagai aplikasi web yang setara.")

# 3. Dataset + dashboard
s = new_slide("Dataset dan dashboard", "classicmodels: 122 customer, 326 order, total sales $9.604.190,61")
bullets(s, [
    "8 tabel relasional, periode 2003–2005.",
    "Tiga halaman: Home, Products, Sales.",
    "Home: KPI, top negara, customer per benua, sales per tahun.",
    "Sales: YoY, MoM, QoQ.",
], width=5.0)
image(s, "axon-home.png", left=5.9, width=7.0)
notes(s, "Angka KPI sama dengan dashboard asli: total sales 9,6 juta dolar, 326 order, 122 customer.")

# 4. Arsitektur
s = new_slide("Arsitektur", "Semua port host terikat 127.0.0.1")
bullets(s, [
    "nginx (8080) → Streamlit (8501) → MySQL classicmodels.",
    "Exporter :9102 menyajikan /metrics dan /healthz.",
    "Prometheus + cAdvisor + node-exporter + nginx-exporter.",
    "Fluent Bit → Loki → Grafana.",
    "Registry lokal + pipeline; Gitea disediakan opsional.",
])
notes(s, "Jaringan dipisah: edge, app, db, observability. Database tidak pernah dipublish ke host.")

# 5. Plan & code
s = new_slide("Plan dan code")
bullets(s, [
    "Rancangan + risiko + keputusan (Streamlit, DB read-only).",
    "Satu repo: app, deploy, observability, security, docs, evidence.",
    "18 unit test: total sales, filter, data non-ASCII, kontrak query.",
    "Secret di .env; user aplikasi hanya SELECT.",
])
notes(s, "Tahap plan mendokumentasikan trade-off. Code menghasilkan tes yang mengunci angka acuan.")

# 6. Build & test
s = new_slide("Build dan security gate")
bullets(s, [
    "Dockerfile multi-stage; non-root uid 10001; read-only; cap_drop ALL.",
    "Gate: pytest → Gitleaks → Semgrep → Trivy → SBOM.",
    "Upgrade dependency + patch base image menurunkan temuan ke 0 HIGH/CRITICAL.",
    "Evidence: evidence/ci/<commit>/.",
])
notes(s, "Awalnya Trivy menemukan banyak CVE di Pillow, cryptography, dan paket OS. "
         "Setelah upgrade dan apt upgrade, hasilnya nol HIGH/CRITICAL.")

# 7. Release & deploy
s = new_slide("Release dan deploy")
bullets(s, [
    "Image diberi tag commit SHA, bukan latest.",
    "Push ke registry lokal 127.0.0.1:5000.",
    "Deploy memakai image dari registry (bukan build ulang).",
    "Image digest: sha256:94fd867f… (tercatat di manifest).",
])
notes(s, "Traceability: commit 0596f50 → image digest 94fd867f → container yang berjalan.")

# 8. Operate: log
s = new_slide("Operate: log terpusat")
bullets(s, [
    "Fluent Bit membaca log Docker, mengirim ke Loki.",
    "Panel log di Grafana, bisa dicari dengan LogQL.",
    "Retensi 7 hari diatur compactor.",
], width=5.2)
image(s, "grafana-app.png", left=5.9, width=7.0)
notes(s, "Log dari seluruh container terkumpul. Panel ini menampilkan log terbaru dan bisa difilter.")

# 9. Monitor
s = new_slide("Monitor: metrics dan alert")
bullets(s, [
    "App: page views, p95 query, error rate, DB up.",
    "Infra: CPU/memory container, disk host, target up.",
    "Alert: AppDown, DbDown, error rate, slow query, disk.",
    "Bukti: DbDown firing lalu resolved.",
])
notes(s, "Saat database dimatikan, axon_db_up menjadi 0 dan alert DbDown menyala setelah satu menit.")

# 10. Keamanan
s = new_slide("Keamanan")
bullets(s, [
    "Container non-root, read-only, cap_drop ALL, no-new-privileges.",
    "DB tidak dipublish; user aplikasi hanya SELECT.",
    "Secret tidak masuk repo; rotasi didokumentasikan.",
    "Trivy HIGH/CRITICAL = 0; SBOM CycloneDX tersedia.",
])
notes(s, "Least privilege diterapkan pada container, database, dan jaringan.")

# 11. Insiden
s = new_slide("Insiden dan pembelajaran")
bullets(s, [
    "Simulasi: database dimatikan.",
    "DbDown firing; query error tercatat; dashboard tidak dapat data.",
    "Respons: hidupkan DB, pulihkan grant, verifikasi health.",
    "Pelajaran: butuh alert, runbook, dan backup/restore teruji.",
], width=6.0)
image(s, "alert-firing.png", left=6.9, width=6.0)
notes(s, "Insiden simulasi menunjukkan alert bekerja. Backup juga diuji restore: 122 customer kembali.")

# 12. Kesimpulan
s = new_slide("Kesimpulan")
bullets(s, [
    "Rantai plan → operate terbukti dengan evidence tertaut.",
    "Commit → image digest → deploy → log → metric → alert.",
    "Keterbatasan: tanpa IAM/TLS/DAST, data statis, setup CI manual.",
    "Rekomendasi: Keycloak, TLS, DAST, Alertmanager, backup otomatis.",
])
notes(s, "Yang dinilai bukan hanya dashboard di ujung kanan, tetapi bagaimana ia dibangun, "
         "diuji, dirilis, dijalankan, dan dipantau.")

prs.save(OUT)
print("saved", OUT)
