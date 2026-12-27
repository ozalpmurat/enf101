# 14. hafta: bulut tabanlı IoT çalışma mimarisi (12,6 cm basım genişliğine göre).
# Merkezde bulut = üreticinin sunucusu (depolama, analiz, bildirim).
# Ev ağı ve uygulama bulut üzerinden bağlanır; ev cihazları ev ağına bağlanır.
# Kullanım: python3 diyagram_betikleri/diagram-iot-akis.py [--kontrol]
# Çıktı: hafta-14-mobil-giyilebilir/gorseller/diagram-iot-akis.png

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyArrowPatch, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-14-mobil-giyilebilir" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 12.6, 4.2
KUTU_W = 3.00
SOL_X = 0.25
SAG_W = 3.30
SAG_X = G - 0.25 - SAG_W
UST_Y, UST_H = 2.45, 1.40
ALT_Y, ALT_H = 0.20, 1.85
UYG_Y, UYG_H = 1.30, 1.70

# Bulut: üst üste binen elipslerin birleşimi; önce lacivert büyük, sonra beyaz normal
BULUT = [
    (6.05, 2.00, 4.26, 1.54),
    (4.73, 2.16, 1.90, 1.54),
    (5.53, 2.58, 2.01, 1.75),
    (6.63, 2.53, 2.24, 1.86),
    (7.43, 2.10, 1.90, 1.54),
]

KUTULAR = [
    # (x, y, w, h, başlık, gövde, başlık_y, gövde_y)
    (SOL_X, UST_Y, KUTU_W, UST_H, "EV AĞI",
     "WiFi yönlendirici\ncihazlar aynı ağda", UST_Y + UST_H - 0.36, UST_Y + 0.60),
    (SOL_X, ALT_Y, KUTU_W, ALT_H, "EV CİHAZLARI",
     "kombi termostatı\nsıcaklık, gaz\nsu baskını, hırsız\nkamera",
     ALT_Y + ALT_H - 0.36, ALT_Y + 0.68),
    (SAG_X, UYG_Y, SAG_W, UYG_H, "MOBİL UYGULAMA",
     "telefon uygulaması\ngörüntüleme,\nkumanda",
     UYG_Y + UYG_H - 0.36, UYG_Y + 0.62),
]
BASLIK_FS, GOVDE_FS, SUNUCU_FS, SUNUCU_ALT_FS = 8.0, 7.4, 7.8, 7.8


def olc(fig, ax, metin, fs, bold=False):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x0, _), (x1, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    return x1 - x0


fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, G)
ax.set_ylim(0, Y)
ax.axis("off")
ax.add_patch(FancyBboxPatch((0.08, 0.07), G - 0.16, Y - 0.14,
             boxstyle="round,pad=0.02,rounding_size=0.10",
             linewidth=0, facecolor=ZEMIN, zorder=0))

# Bulut = üreticinin sunucusu
for cx, cy, w, h in BULUT:
    ax.add_patch(Ellipse((cx, cy), w + 0.12, h + 0.12,
                         facecolor=LAC, edgecolor="none", zorder=2))
for cx, cy, w, h in BULUT:
    ax.add_patch(Ellipse((cx, cy), w, h,
                         facecolor="white", edgecolor="none", zorder=3))
ax.text(6.05, 2.58, "ÜRETİCİ SUNUCUSU\n(bulut)", ha="center", va="center",
        fontsize=SUNUCU_FS, color=MAVI, fontweight="bold",
        linespacing=1.15, zorder=5)
ax.text(6.05, 1.76, "depolama, analiz,\nbildirim", ha="center", va="center",
        fontsize=SUNUCU_ALT_FS, color=GRI, linespacing=1.3, zorder=5)

# Kutular
for x, y, w, h, baslik, govde, baslik_y, govde_y in KUTULAR:
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                 boxstyle="round,pad=0.02,rounding_size=0.09",
                 linewidth=1.4, edgecolor=LAC, facecolor="white", zorder=4))
    ax.text(x + w / 2, baslik_y, baslik, ha="center", va="center",
            fontsize=BASLIK_FS, color=MAVI, fontweight="bold", zorder=5)
    ax.text(x + w / 2, govde_y, govde, ha="center", va="center",
            fontsize=GOVDE_FS, color=GRI, linespacing=1.35, zorder=5)

# Oklar
# Ev cihazları -> ev ağı (yukarı)
ax.add_patch(FancyArrowPatch((1.75, 2.08), (1.75, 2.42),
             arrowstyle="-|>", mutation_scale=8, linewidth=1.3,
             color=MAVI, shrinkA=0, shrinkB=0, zorder=1))
# Ev ağı <-> bulut (üretici sunucusu)
ax.add_patch(FancyArrowPatch((3.28, 3.15), (4.07, 2.55),
             arrowstyle="<|-|>", mutation_scale=8, linewidth=1.3,
             color=MAVI, shrinkA=0, shrinkB=0, zorder=1))
# Bulut (üretici sunucusu) <-> uygulama
ax.add_patch(FancyArrowPatch((8.35, 2.15), (SAG_X - 0.03, 2.15),
             arrowstyle="<|-|>", mutation_scale=8, linewidth=1.3,
             color=MAVI, shrinkA=0, shrinkB=0, zorder=1))

if "--kontrol" in sys.argv:
    sorun = 0
    for x, y, w, h, baslik, govde, *_ in KUTULAR:
        ic = (SAG_W if w == SAG_W else KUTU_W) - 0.26
        if olc(fig, ax, baslik, BASLIK_FS, True) > ic:
            print("TAŞIYOR:", baslik)
            sorun += 1
        for satir in govde.split("\n"):
            if olc(fig, ax, satir, GOVDE_FS) > ic:
                print("TAŞIYOR:", satir)
                sorun += 1
    for satir in ("ÜRETİCİ SUNUCUSU", "(bulut)"):
        if olc(fig, ax, satir, SUNUCU_FS, True) > 3.2:
            print("TAŞIYOR:", satir)
            sorun += 1
    for satir in ("depolama, analiz,", "bildirim"):
        if olc(fig, ax, satir, SUNUCU_ALT_FS) > 3.0:
            print("TAŞIYOR:", satir)
            sorun += 1
    print(f"şema: bulut (üretici sunucusu) + {len(KUTULAR)} kutu, {G} × {Y} cm")
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-iot-akis.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
