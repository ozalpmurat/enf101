# 14. hafta: giyilebilir cihazlarda sensör verisinin yolu (12,6 cm basım genişliğine göre).
# Kullanım: python3 diyagram_betikleri/diagram-giyilebilir.py [--kontrol]
# Çıktı: hafta-14-mobil-giyilebilir/gorseller/diagram-giyilebilir.png

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-14-mobil-giyilebilir" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 12.6, 3.5
KART_W = 2.78
BOSLUK = 0.40
SOL_X = 0.14
KART_Y, KART_H = 0.20, 3.10

KOLONLAR = [
    ("SENSÖR", "hareket\nnabız\noksijen\nGPS\nmikrofon"),
    ("VERİ", "adım, uyku\nnabız\nkonum\nses"),
    ("ANALİZ", "aktivite\nuyku düzeni\nstres göstergesi\nrota"),
    ("KİM GÖRÜYOR?", "siz\nuygulama\nüçüncü taraflar"),
]
BASLIK_FS, ALT_FS = 8.0, 7.2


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

for i, (baslik, alt) in enumerate(KOLONLAR):
    x = SOL_X + i * (KART_W + BOSLUK)
    ax.add_patch(FancyBboxPatch((x, KART_Y), KART_W, KART_H,
                 boxstyle="round,pad=0.02,rounding_size=0.09",
                 linewidth=1.4, edgecolor=LAC, facecolor="white", zorder=2))
    ax.text(x + KART_W / 2, KART_Y + KART_H - 0.45, baslik, ha="center",
            va="center", fontsize=BASLIK_FS, color=MAVI, fontweight="bold",
            zorder=3)
    ax.text(x + KART_W / 2, KART_Y + KART_H - 1.62, alt, ha="center",
            va="center", fontsize=ALT_FS, color=GRI, linespacing=1.55, zorder=3)
    if i < len(KOLONLAR) - 1:
        ax.add_patch(FancyArrowPatch((x + KART_W + 0.05, KART_Y + KART_H / 2),
                     (x + KART_W + BOSLUK - 0.05, KART_Y + KART_H / 2),
                     arrowstyle="-|>", mutation_scale=11,
                     linewidth=1.2, color=MAVI, zorder=1))

if "--kontrol" in sys.argv:
    sorun = 0
    ic = KART_W - 0.28
    for baslik, alt in KOLONLAR:
        for s, fs, b in ((baslik, BASLIK_FS, True), (alt, ALT_FS, False)):
            for satir in s.split("\n"):
                if olc(fig, ax, satir, fs, b) > ic:
                    print("TAŞIYOR:", satir)
                    sorun += 1
    print(f"şema: {len(KOLONLAR)} kutu, {G} × {Y} cm")
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-giyilebilir.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
