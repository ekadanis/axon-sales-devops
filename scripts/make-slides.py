"""Bangun deck presentasi yang menjawab catatan dosen:
'Rantai mulai plan, code sampai operate. Apa saja yang Anda lakukan.'
"""
from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / "evidence" / "screenshots"
OUT = ROOT / "docs" / "Axon-Sales-DevOps.pptx"
TOTAL = 15

NAVY = RGBColor(0x1F, 0x4E, 0x79)
GREEN = RGBColor(0x2E, 0x8B, 0x57)
DARK = RGBColor(0x1F, 0x29, 0x33)
GREY = RGBColor(0x5B, 0x67, 0x73)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT = RGBColor(0xEE, 0xF3, 0xF8)
LIGHT_GREEN = RGBColor(0xE8, 0xF3, 0xEC)
AMBER = RGBColor(0xB4, 0x6B, 0x00)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)


def bg(slide, color=WHITE):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def textbox(slide, left, top, width, height, text, size=16, color=DARK, bold=False, align=None):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.color.rgb = color
    p.font.bold = bold
    if align:
        p.alignment = align
    return box


def footer(slide, number: int):
    textbox(slide, 11.9, 7.05, 1.2, 0.3, f"{number} / {TOTAL}", size=10, color=GREY, align=PP_ALIGN.RIGHT)
    textbox(slide, 0.7, 7.05, 7.0, 0.3, "Axon Sales DevOps Platform — Eka Danis Saputri", size=9, color=GREY)


def new_slide(title: str, badge: str | None = None, subtitle: str | None = None, number: int = 0):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.16))
    bar.fill.solid()
    bar.fill.fore_color.rgb = GREEN
    bar.line.fill.background()

    textbox(s, 0.7, 0.35, 9.5 if badge else 11.9, 0.8, title, size=28, color=NAVY, bold=True)
    if subtitle:
        textbox(s, 0.72, 1.05, 11.9, 0.45, subtitle, size=13, color=GREY)

    if badge:
        chip = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.6), Inches(0.4), Inches(2.0), Inches(0.5))
        chip.fill.solid()
        chip.fill.fore_color.rgb = NAVY
        chip.line.fill.background()
        tf = chip.text_frame
        tf.margin_left = Inches(0.05)
        tf.margin_right = Inches(0.05)
        p = tf.paragraphs[0]
        p.text = badge
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = WHITE

    if number:
        footer(s, number)
    return s


def bullets(slide, items: list[str], left=0.8, top=1.75, width=6.2, size=14.5, space=7):
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(5.0))
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.size = Pt(size)
        p.font.color.rgb = DARK
        p.space_after = Pt(space)
    return box


def evidence(slide, lines: list[str], left=0.8, top=5.75, width=11.8, height=1.05):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = LIGHT_GREEN
    box.line.color.rgb = GREEN
    box.line.width = Pt(1)
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.18)
    tf.margin_right = Inches(0.15)
    tf.margin_top = Inches(0.08)
    tf.margin_bottom = Inches(0.05)
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.font.size = Pt(11.5)
        p.font.color.rgb = DARK
        p.space_after = Pt(2)
    return box


def side_card(slide, title: str, lines: list[str], left=7.35, top=1.75, width=5.25, height=3.6):
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = LIGHT
    box.line.color.rgb = RGBColor(0xC9, 0xD6, 0xE3)
    box.line.width = Pt(1)
    tb = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.15), Inches(width - 0.35), Inches(height - 0.25))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.alignment = PP_ALIGN.LEFT
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.space_after = Pt(8)
    for line in lines:
        q = tf.add_paragraph()
        q.text = line
        q.alignment = PP_ALIGN.LEFT
        q.font.size = Pt(11.5)
        q.font.color.rgb = DARK
        q.space_after = Pt(5)
    return box


def image(slide, name: str, left: float, top: float, width: float):
    path = SHOTS / name
    if path.exists():
        slide.shapes.add_picture(str(path), Inches(left), Inches(top), width=Inches(width))


def notes(slide, text: str):
    slide.notes_slide.notes_text_frame.text = text


# ---------------------------------------------------------------- 1 Judul
s = prs.slides.add_slide(prs.slide_layouts[6])
bg(s, NAVY)
textbox(s, 0.9, 1.6, 11.5, 0.5, "TUGAS DEVOPS / DEVSECOPS", size=15, color=RGBColor(0xB9, 0xD1, 0xEA), bold=True)
textbox(s, 0.9, 2.15, 11.6, 1.6, "Dari Plan sampai Operate:\napa yang saya lakukan", size=42, color=WHITE, bold=True)
textbox(
    s, 0.92, 4.05, 11.2, 0.9,
    "Membangun Axon Sales sebagai service yang dapat direproduksi, aman, teramati, dan punya bukti di setiap tahap.",
    size=17, color=RGBColor(0xD9, 0xE2, 0xF3),
)
textbox(s, 0.92, 5.5, 11.0, 1.0, "Eka Danis Saputri  ·  D4 Teknik Informatika  ·  15 Desember 2026", size=15, color=RGBColor(0xD9, 0xE2, 0xF3))
notes(s, "Assalamu'alaikum. Presentasi ini menjawab catatan dosen: yang dinilai adalah rantai "
         "plan, code, sampai operate—apa saja yang saya lakukan—bukan hanya tampilan akhir dashboard.")

# ---------------------------------------------------------------- 2 Apa yang dinilai
s = new_slide("Rantai, bukan hanya hasil akhir", number=2)
quote = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.55), Inches(11.8), Inches(0.95))
quote.fill.solid()
quote.fill.fore_color.rgb = LIGHT
quote.line.fill.background()
tf = quote.text_frame
tf.word_wrap = True
tf.margin_left = Inches(0.25)
tf.margin_top = Inches(0.12)
p = tf.paragraphs[0]
p.text = "“Rantai mulai plan, code sampai operate. Apa saja yang Anda lakukan. Hintnya ada di Bab 1. Jadi saya tidak melihat di akhir (sebelah kanan) saja.”"
p.font.size = Pt(13.5)
p.font.color.rgb = NAVY
p.font.italic = True

# diagram 8 tahap
stages = ["PLAN", "CODE", "BUILD", "TEST", "RELEASE", "DEPLOY", "OPERATE", "MONITOR"]
x = 0.8
for i, st in enumerate(stages):
    box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(2.8), Inches(1.32), Inches(0.58))
    box.fill.solid()
    box.fill.fore_color.rgb = NAVY if i < 4 else GREEN
    box.line.fill.background()
    tp = box.text_frame.paragraphs[0]
    tp.text = st
    tp.alignment = PP_ALIGN.CENTER
    tp.font.size = Pt(10.5)
    tp.font.bold = True
    tp.font.color.rgb = WHITE
    if i < len(stages) - 1:
        textbox(s, x + 1.32, 2.83, 0.2, 0.5, "→", size=13, color=GREY, bold=True, align=PP_ALIGN.CENTER)
    x += 1.47

feedback = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(3.55), Inches(11.75), Inches(0.45))
feedback.fill.solid()
feedback.fill.fore_color.rgb = LIGHT_GREEN
feedback.line.fill.background()
p = feedback.text_frame.paragraphs[0]
p.text = "Evidence & feedback dari operasi kembali menjadi input perencanaan (Bab 1: siklus berulang, evidence as product)"
p.alignment = PP_ALIGN.CENTER
p.font.size = Pt(11)
p.font.color.rgb = GREEN
p.font.bold = True

bullets(s, [
    "• Setiap tahap saya kerjakan dengan urutan yang bisa ditelusuri.",
    "• Setiap tahap meninggalkan bukti: file, output perintah, report, screenshot.",
    "• Fokus presentasi: “apa yang saya lakukan”, bukan sekadar “apa hasilnya”.",
], top=4.25, width=11.8, size=14.5)
evidence(s, [
    "Yang dirujuk: bab-01.md — siklus DevOps, evidence as product, security gate, shift-left/right, shared responsibility.",
], top=6.35, height=0.6)
notes(s, "Catatan dosen saya terjemahkan menjadi tiga prinsip: kerjakan seluruh rantai, tinggalkan bukti, "
         "dan tunjukkan keputusan di setiap tahap. Delapan tahap di Bab 1 saya jadikan kerangka slide.")

# ---------------------------------------------------------------- 3 Konteks
s = new_slide("Konteks: dari BI menjadi service", badge="KONTEKS", number=3)
bullets(s, [
    "Materi awal: database classicmodels + file Power BI Axon Sales.",
    "Kendala: Power BI Desktop tidak bisa di-host/dimonitor di Linux.",
    "Keputusan: dashboard dibangun ulang sebagai aplikasi web Streamlit yang setara.",
    "Data: 122 customer, 326 order, 2.996 order detail, total sales $9.604.190,61.",
    "Tiga halaman: Home, Products, Sales (YoY/MoM/QoQ).",
], width=6.0, top=1.6, size=14)
image(s, "axon-home.png", left=6.55, top=1.55, width=6.2)
notes(s, "Proyek ini berangkat dari tugas BI Axon Sales. Karena Power BI tidak bisa dijalankan sebagai "
         "service di Linux, saya membangun ekuivalen web-nya agar bisa masuk rantai DevOps. Angka KPI tetap sama.")

# ---------------------------------------------------------------- 4 Arsitektur
s = new_slide("Satu repo, delapan komponen", badge="ARSITEKTUR", number=4)
bullets(s, [
    "nginx (8080) → Streamlit (8501) → MySQL (read-only user).",
    "Exporter :9102 → /metrics dan /healthz (cek DB).",
    "Prometheus + cAdvisor + node-exporter + nginx-exporter → Grafana.",
    "Fluent Bit → Loki → panel log di Grafana.",
    "Registry lokal :5000 + scripts/ci.sh untuk build, scan, push, deploy.",
    "Semua port host terikat 127.0.0.1; jaringan dipisah per fungsi.",
], width=6.4, top=1.6, size=13.8, space=6)
evidence(s, [
    "Repo: app/ · db/init/ · deploy/ · observability/ · security/ · scripts/ · docs/ · evidence/",
    "Konfigurasi: deploy/compose*.yml · observability/prometheus/prometheus.yml",
], left=0.8, top=5.35, width=11.8, height=0.95)
notes(s, "Semua ada dalam satu repo. nginx jadi pintu masuk, Streamlit aplikasi, MySQL sumber data, "
         "Prometheus dan Loki mengumpulkan metrik/log, Grafana menampilkan. Registry lokal menyimpan image "
         "yang sudah diuji dan dipindai.")

# ---------------------------------------------------------------- 5 PLAN
s = new_slide("PLAN — Menentukan tujuan dan risiko", badge="1 · PLAN", number=5)
bullets(s, [
    "Menulis tujuan, non-goal, dan kriteria sukses.",
    "Membandingkan tiga pendekatan: Streamlit, Metabase, Grafana; memilih Streamlit (ringan, bisa di-CI, mudah diinstrumentasi).",
    "Mencatat risiko: Power BI tidak hostable, waktu, resource, setup CI.",
    "Menetapkan scope MVP: dashboard + observability + pipeline; Keycloak/DAST ditunda.",
    "Menentukan port, jaringan, aturan keamanan, dan bentuk evidence.",
], width=6.1, top=1.6, size=13.5)
side_card(s, "Keputusan utama", [
    "• Streamlit dipilih dari 3 opsi (Metabase, Grafana dipertimbangkan).",
    "• Database user read-only.",
    "• Scope MVP dulu; extension ditunda.",
    "• Semua port host di 127.0.0.1.",
])
evidence(s, [
    "Bukti: docs/superpowers/specs/2026-12-13-axon-sales-devops-design.md (rancangan, trade-off, risiko)",
    "docs/runbook.md · README.md · daftar risiko dan batasan",
], top=5.75, height=0.95)
notes(s, "Di tahap plan saya tidak langsung coding. Saya tulis rancangan, memilih pendekatan dengan alasan, "
         "mengidentifikasi risiko, lalu menentukan apa yang masuk MVP dan apa yang sengaja ditunda.")

# ---------------------------------------------------------------- 6 CODE
s = new_slide("CODE — Aplikasi yang bisa diuji dan aman", badge="2 · CODE", number=6)
bullets(s, [
    "Membuat repo tunggal dan memisahkan tanggung jawab per modul: db, queries, pages, charts, observability.",
    "Menulis query dengan parameter terikat (tidak ada string SQL dari input pengguna).",
    "Menulis 18 unit test: angka acuan, filter, data non-ASCII, kontrak query.",
    "Menjaga secret tetap di luar repo (.env); user database aplikasi hanya SELECT.",
    "Menggunakan git commit bertahap sebagai jejak perubahan.",
], width=6.1, top=1.6, size=13.5)
side_card(s, "Struktur modul", [
    "app/db.py — koneksi SQLAlchemy",
    "app/queries.py — query berparameter",
    "app/pages.py — 3 halaman dashboard",
    "app/charts.py — visual Plotly",
    "app/observability.py — metrics/health",
    "app/tests/ — 18 unit test",
])
evidence(s, [
    "Bukti: git log · app/queries.py · app/tests/ (18 passed) · .gitignore ( .env tidak dilacak )",
    "Verifikasi keamanan: user axon hanya bisa SELECT; CREATE/INSERT ditolak database.",
], top=5.75, height=0.95)
notes(s, "Di tahap code saya membagi kode per tanggung jawab, menulis tes yang mengunci angka acuan—total sales "
         "9,6 juta, 122 customer, 326 order—lalu memastikan secret tidak masuk repo dan user DB hanya bisa membaca.")

# ---------------------------------------------------------------- 7 BUILD
s = new_slide("BUILD — Image konsisten dan hardened", badge="3 · BUILD", number=7)
bullets(s, [
    "Menulis Dockerfile multi-stage: dependency dibangun di builder, runtime memakai python:3.12-slim.",
    "Menjalankan sebagai user non-root (uid 10001).",
    "Root filesystem read-only, tmpfs untuk /tmp, cap_drop ALL, no-new-privileges.",
    "Healthcheck memanggil /healthz yang benar-benar mengecek database.",
    "Menambahkan apt upgrade + dependency terbaru untuk menutup CVE.",
], width=6.1, top=1.6, size=13.5)
side_card(s, "Kontrol container", [
    "USER appuser (uid 10001)",
    "read_only: true + tmpfs /tmp",
    "cap_drop: ALL",
    "no-new-privileges: true",
    "healthcheck → /healthz (cek DB)",
    "image tag = commit SHA",
])
evidence(s, [
    "Bukti: app/Dockerfile · app/entrypoint.sh · deploy/compose.yml",
    "Hasil: image 1,45 GB, user appuser, healthcheck PASS; image ditandai commit SHA.",
], top=5.75, height=0.95)
notes(s, "Build bukan sekadar membuat image. Saya buat multi-stage, non-root, read-only, membatasi capability, "
         "dan healthcheck yang mengecek database—bukan sekadar prose 200.")

# ---------------------------------------------------------------- 8 TEST & ASSURE
s = new_slide("TEST & ASSURE — Gate yang bisa gagal", badge="4 · TEST", number=8)
bullets(s, [
    "Menjalankan gate berurutan: pytest → Gitleaks → Semgrep → Trivy → SBOM.",
    "Gitleaks: memastikan tidak ada secret di riwayat git.",
    "Semgrep: aturan SAST lokal untuk hardcoded password.",
    "Trivy: memindai image; gagal bila HIGH/CRITICAL.",
    "Temuan awal banyak CVE (Pillow, cryptography, paket OS) → upgrade dependency + patch base → 0 HIGH/CRITICAL.",
], width=6.1, top=1.6, size=13.2, space=5)
side_card(s, "Hasil gate", [
    "pytest — 18 passed",
    "Gitleaks — PASS",
    "Semgrep — PASS",
    "Trivy — 0 HIGH / CRITICAL",
    "SBOM — CycloneDX tersimpan",
], height=3.3)
evidence(s, [
    "Bukti: evidence/ci/0596f50/pipeline.log · gitleaks.json · semgrep.sarif · trivy.json (0 vuln) · sbom.cdx.json",
    "Prinsip Bab 1: security gate punya input, threshold, kondisi PASS/FAIL, dan evidence—bukan sekadar alat.",
], top=5.45, height=1.15)
notes(s, "Ini bagian favorit saya untuk dijelaskan: gate-nya nyata karena pernah gagal. Trivy awalnya menemukan "
         "banyak kerentanan, saya perbaiki dependency dan base image, lalu dijalankan ulang sampai nol HIGH/CRITICAL.")

# ---------------------------------------------------------------- 9 RELEASE
s = new_slide("RELEASE — Artefak teruji = yang dirilis", badge="5 · RELEASE", number=9)
bullets(s, [
    "Memberi tag image dengan commit SHA (bukan latest).",
    "Mem-push image ke registry lokal 127.0.0.1:5000.",
    "Menghasilkan SBOM CycloneDX dan menyimpan report per commit.",
    "Mencatat image digest dan menautkannya ke commit di evidence manifest.",
    "Memastikan deploy memakai image dari registry, bukan build ulang.",
], width=6.1, top=1.6, size=13.5)
side_card(s, "Jejak artefak", [
    "Commit: 0596f50",
    "Tag image: axon-sales:0596f50",
    "Registry: 127.0.0.1:5000",
    "Digest: sha256:94fd867f…",
    "SBOM: evidence/ci/0596f50/sbom.cdx.json",
])
evidence(s, [
    "Bukti: registry 127.0.0.1:5000/axon-sales:0596f50",
    "Image ID: sha256:94fd867f4a6b31d1e463276660dfc14ec3e794dafb1c7e8f1f9df9be5a4e0120",
    "Tercatat di evidence/manifest.md",
], top=5.6, height=1.1)
notes(s, "Release menjawab pertanyaan: apakah image yang diuji sama dengan yang dijalankan? Saya pakai tag commit, "
         "push ke registry, catat digest, dan deploy mengambil image yang sama persis.")

# ---------------------------------------------------------------- 10 DEPLOY
s = new_slide("DEPLOY — Jalan dari clone bersih", badge="6 · DEPLOY", number=10)
bullets(s, [
    "Menulis Compose untuk db, app, proxy, observability, logging, dan registry.",
    "Membuat scripts/bootstrap.sh: clone bersih → .env dibuat otomatis dengan password acak.",
    "Menjalankan stack dengan satu perintah: make full (atau make init + make full).",
    "Port hanya di 127.0.0.1; database tidak dipublish ke host.",
    "Menguji backup dan restore: 122 customer kembali dari dump.",
], width=6.1, top=1.6, size=13.5)
side_card(s, "Dari clone bersih", [
    "1. git clone …",
    "2. make init  (generate .env)",
    "3. make full  (semua service)",
    "4. ./scripts/verify-stack.sh",
    "Restore test: 122 customer kembali",
])
evidence(s, [
    "Bukti: scripts/verify-stack.sh (health 200, target up 5/5, port loopback) · scripts/backup.sh · scripts/restore-test.sh",
    "Demo bersih: git clone → make init → make full → dashboard terbuka.",
], top=5.75, height=0.95)
notes(s, "Deploy saya uji bukan hanya di laptop ini, tapi dari clone bersih: bootstrap membuat .env, compose menjalankan "
         "semua service, verify-stack memeriksa health, target, log, dan port. Backup juga diuji restore.")

# ---------------------------------------------------------------- 11 OPERATE (log)
s = new_slide("OPERATE — Log terkumpul dan bisa dicari", badge="7 · OPERATE", number=11)
bullets(s, [
    "Fluent Bit membaca log Docker semua container dan mengirimnya ke Loki.",
    "Grafana membaca Loki dan menampilkan panel “Log terbaru (Loki)”.",
    "Log bisa dicari dengan LogQL, misalnya {job=\"fluent-bit\"} |= \"error\".",
    "Retensi 7 hari diatur otomatis oleh compactor Loki.",
    "Docker logs tetap tersedia untuk pemeriksaan cepat per container.",
], left=0.8, top=1.6, width=5.6, size=13.2, space=5)
image(s, "grafana-app-logs.png", left=6.75, top=2.5, width=5.9)
evidence(s, [
    "Bukti: evidence/screenshots/grafana-app-logs.png · evidence/log-sample.json",
    "Konfigurasi: observability/fluent-bit/fluent-bit.conf · observability/loki/loki-config.yaml",
], top=5.9, height=0.9)
notes(s, "Di tahap operate saya bisa menjawab: apa yang terjadi di sistem? Semua log container dikumpulkan "
         "Fluent Bit ke Loki dan bisa dicari lewat Grafana. Panel ini yang saya tunjukkan saat demo.")

# ---------------------------------------------------------------- 12 MONITOR
s = new_slide("MONITOR — Sehat sebelum dikeluhkan", badge="8 · MONITOR", number=12)
bullets(s, [
    "Exporter aplikasi menyajikan /metrics dan /healthz (cek DB).",
    "Metrik: page views, p95 durasi query, error rate, DB up.",
    "Metrik infrastruktur: CPU/memory container, disk host, nginx, target up.",
    "Lima alert rule: AppDown, DbDown, HighQueryErrorRate, SlowQueryP95, DiskAlmostFull.",
    "Dashboard Grafana: Axon — Application dan Axon — Infrastructure.",
], left=0.8, top=1.6, width=5.6, size=13.2, space=5)
image(s, "grafana-app-metrics.png", left=6.75, top=1.75, width=5.9)
evidence(s, [
    "Bukti: evidence/screenshots/grafana-app-metrics.png · grafana-infra.png · prometheus-targets.json (5/5 up)",
    "Konfigurasi: observability/prometheus/rules.yml · observability/grafana/dashboards/",
], top=5.9, height=0.9)
notes(s, "Monitoring menjawab: seberapa sehat sistemnya? Saya menyediakan metrik aplikasi dan infrastruktur, "
         "lima alert rule, dan dua dashboard Grafana. Target Prometheus semuanya up.")

# ---------------------------------------------------------------- 13 LEARN / insiden
s = new_slide("LEARN — Insiden diuji, bukan ditulis", badge="TINDAK LANJUT", number=13)
bullets(s, [
    "Simulasi: database dimatikan saat sistem berjalan.",
    "axon_db_up menjadi 0; query dashboard gagal; error tercatat.",
    "Alert DbDown menyala setelah 1 menit (terbukti firing di Prometheus).",
    "Respons: hidupkan DB, kembalikan grant, verifikasi /healthz dan dashboard.",
    "Pelajaran: runbook, postmortem, backup/restore teruji, sebagai umpan balik ke plan.",
], width=6.2, top=1.6, size=13.6, space=5)
image(s, "alert-firing.png", left=6.9, top=2.0, width=5.9)
evidence(s, [
    "Bukti: evidence/screenshots/alert-firing.png · evidence/alert-dbdown.json · docs/incident-2026-12-13.md · docs/runbook.md",
], top=5.9, height=0.7)
notes(s, "Ini menutup siklus: saya sengaja mematikan database, menunjukkan alert DbDown benar-benar menyala, "
         "lalu memulihkan dan menulis postmortem. Hasilnya menjadi perbaikan untuk tahap plan berikutnya.")

# ---------------------------------------------------------------- 14 Peta bukti
s = new_slide("Peta bukti: setiap tahap bisa ditunjuk", number=14)
rows = [
    ("Tahap", "Yang saya lakukan", "Bukti"),
    ("Plan", "Rancangan, trade-off, risiko, scope MVP", "docs/superpowers/specs/…-design.md, docs/runbook.md"),
    ("Code", "Repo modular, query aman, 18 unit test, tanpa secret", "git log, app/tests/, .gitignore"),
    ("Build", "Dockerfile multi-stage, non-root, read-only, healthcheck", "app/Dockerfile, deploy/compose.yml"),
    ("Test", "Gate pytest, Gitleaks, Semgrep, Trivy, SBOM", "evidence/ci/0596f50/ (PASS, 0 HIGH/CRITICAL)"),
    ("Release", "Tag commit, push registry, catat digest", "evidence/manifest.md, registry :5000"),
    ("Deploy", "Compose satu perintah, port loopback, backup/restore", "scripts/bootstrap.sh, verify-stack.sh"),
    ("Operate", "Log Fluent Bit → Loki → panel Grafana", "grafana-app-logs.png, log-sample.json"),
    ("Monitor", "Metrics, 5 alert, 2 dashboard, DbDown firing", "grafana-app-metrics.png, alert-dbdown.json"),
]
table = s.shapes.add_table(len(rows), 3, Inches(0.8), Inches(1.6), Inches(11.8), Inches(4.9)).table
table.columns[0].width = Inches(1.35)
table.columns[1].width = Inches(5.0)
table.columns[2].width = Inches(5.45)
for r, row in enumerate(rows):
    for c, val in enumerate(row):
        cell = table.cell(r, c)
        cell.text = val
        cell.margin_left = Inches(0.08)
        cell.margin_right = Inches(0.06)
        cell.margin_top = Inches(0.03)
        cell.margin_bottom = Inches(0.03)
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(10.5 if r else 11)
            p.font.color.rgb = WHITE if r == 0 else DARK
            p.font.bold = r == 0
        fill = cell.fill
        fill.solid()
        fill.fore_color.rgb = NAVY if r == 0 else (LIGHT if r % 2 == 0 else WHITE)
notes(s, "Slide ini sengaja saya buat sebagai peta: dosen bisa menunjuk satu tahap, lalu saya tunjukkan file buktinya. "
         "Tidak ada tahap yang hanya berupa klaim.")

# ---------------------------------------------------------------- 15 Penutup
s = new_slide("Kesimpulan dan batas jujur", number=15)
bullets(s, [
    "Yang saya lakukan: menjalankan seluruh rantai dari merencanakan sampai mengoperasikan dan memantau.",
    "Bukti saling tertaut: commit → image digest → deploy → log → metrik → alert.",
    "Batas jujur: tanpa IAM/TLS/DAST, data statis 2003–2005, setup CI/Gitea tidak otomatis.",
    "Rencana perbaikan: Keycloak, TLS, DAST, Alertmanager, backup otomatis.",
    "Pesan utama: yang saya bangun bukan hanya ujung kanan dashboard, tetapi cara ia dibuat, diuji, dirilis, dan dijaga.",
], width=11.6, top=1.7, size=15.5, space=10)
box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.55), Inches(11.75), Inches(0.95))
box.fill.solid()
box.fill.fore_color.rgb = NAVY
box.line.fill.background()
tf = box.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Terima kasih — siap menjawab pertanyaan dan menunjukkan evidence per tahap."
p.alignment = PP_ALIGN.CENTER
p.font.size = Pt(16)
p.font.bold = True
p.font.color.rgb = WHITE
notes(s, "Saya tutup dengan batas jujur: ada hal yang belum dikerjakan dan itu saya sebutkan, bukan disembunyikan. "
         "Kalau dosen bertanya detail, saya bisa buka evidence masing-masing tahap.")

prs.save(OUT)
print("saved", OUT)
