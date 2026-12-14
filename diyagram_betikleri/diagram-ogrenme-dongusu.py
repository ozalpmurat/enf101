# 13. hafta: öğrenme döngüsü (9 cm basım genişliğine göre çizim).
# Kullanım: python3 diyagram_betikleri/diagram-ogrenme-dongusu.py [--kontrol]
# Çıktı: hafta-13-uretici-yapay-zeka/gorseller/diagram-ogrenme-dongusu.png

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-13-uretici-yapay-zeka" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"
G, Y = 9.4, 5.7
KUTU_W, KUTU_H = 3.80, 1.55
SOL_X, SAG_X = 0.20, G - 0.20 - KUTU_W
UST_Y, ALT_Y = Y - 0.30 - KUTU_H, 0.55
BASLIK_FS, ALT_FS = 8.2, 7.2

ADIMLAR = [
    (SOL_X, UST_Y, "1", "Kendin düşün", "önce kendi cevabın"),
    (SAG_X, UST_Y, "2", "İstem yaz", "görev, bağlam, biçim"),
    (SAG_X, ALT_Y, "3", "Çıktıyı doğrula", "kaynak, sayı, tarih"),
    (SOL_X, ALT_Y, "4", "Kendi\ncümlelerinle\nyaz", "öğrenme burada olur"),
]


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

for x, y, numara, baslik, alt in ADIMLAR:
    ax.add_patch(FancyBboxPatch((x, y), KUTU_W, KUTU_H,
                 boxstyle="round,pad=0.02,rounding_size=0.09",
                 linewidth=1.3, edgecolor=LAC, facecolor=ZEMIN, zorder=2))
    ax.text(x + 0.18, y + KUTU_H - 0.34, numara, ha="center", va="center",
            fontsize=7.8, color="white", fontweight="bold", zorder=4,
            bbox=dict(boxstyle="circle,pad=0.18", facecolor=MAVI, edgecolor="none"))
    for j, satir in enumerate(baslik.split("\n")):
        ax.text(x + 0.46, y + KUTU_H - 0.33 - j * 0.27, satir, ha="left",
                va="center", fontsize=BASLIK_FS, color=LAC,
                fontweight="bold", zorder=3)
    ax.text(x + 0.18, y + 0.22, alt, ha="left", va="center", fontsize=ALT_FS,
            color=GRI, zorder=3)

UC = 0.05
ax.add_patch(FancyArrowPatch((SOL_X + KUTU_W + UC, UST_Y + KUTU_H / 2),
             (SAG_X - UC, UST_Y + KUTU_H / 2), arrowstyle="-|>",
             mutation_scale=13, linewidth=1.4, color=MAVI, zorder=1))
ax.add_patch(FancyArrowPatch((SAG_X + KUTU_W / 2, UST_Y - UC),
             (SAG_X + KUTU_W / 2, ALT_Y + KUTU_H + UC), arrowstyle="-|>",
             mutation_scale=13, linewidth=1.4, color=MAVI, zorder=1))
ax.add_patch(FancyArrowPatch((SAG_X - UC, ALT_Y + KUTU_H / 2),
             (SOL_X + KUTU_W + UC, ALT_Y + KUTU_H / 2), arrowstyle="-|>",
             mutation_scale=13, linewidth=1.4, color=MAVI, zorder=1))
ax.add_patch(FancyArrowPatch((SOL_X + KUTU_W / 2, ALT_Y + KUTU_H + UC),
             (SOL_X + KUTU_W / 2, UST_Y - UC), arrowstyle="-|>",
             mutation_scale=13, linewidth=1.4, color=MAVI, zorder=1))

ax.text(G / 2, (UST_Y + ALT_Y + KUTU_H) / 2, "her turda\nyeniden başlar",
        ha="center", va="center", fontsize=7.4, color=GRI, style="italic",
        linespacing=1.4, zorder=3)

if "--kontrol" in sys.argv:
    sorun = 0
    for x, y, numara, baslik, alt in ADIMLAR:
        for m, fs, b, sinir in ((baslik, BASLIK_FS, True, KUTU_W - 0.62),
                                (alt, ALT_FS, False, KUTU_W - 0.34)):
            for parca in m.split("\n"):
                if olc(fig, ax, parca, fs, b) > sinir:
                    print("TAŞIYOR:", parca)
                    sorun += 1
    print(f"şema: 4 kutu, {G} cm")
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-ogrenme-dongusu.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
