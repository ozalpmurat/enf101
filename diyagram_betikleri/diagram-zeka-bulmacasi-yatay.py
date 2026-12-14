# 12. hafta: "desen bulma" bulmacasının yatay sürümü.
# 3x3 matris tek sıraya açılır: üçlü gruplar arasında küçük boşluk kalır.
# Her üçlü grupta üç şekil (üçgen, kare, daire) birer kez yer alır; son hücre "?".
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-zeka-bulmacasi-yatay.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-zeka-bulmacasi-yatay.py --kontrol  # taşma denetimi
#
# Çıktı: hafta-12-yapay-zeka-okuryazarligi/gorseller/diagram-zeka-bulmacasi-yatay.png
#
# Dergi taraması kullanılmaz (telif); şema bu ders için özgün olarak çizilir.
# Şemanın içine başlık yazılmaz (AGENTS.md §8).

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-12-yapay-zeka-okuryazarligi" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#F7FAFD"
KENAR = "#C7D8EC"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 21.0, 3.0
M = 0.5
CELL = 2.0
GAP = 0.18
GRUP_ARA = 0.25

# Matris satır satır okunur: 0 üçgen, 1 kare, 2 daire; None = soru işareti.
DUZEN = [0, 1, 2, 2, 0, 1, 1, 2, None]


def sekil(ax, tur, cx, cy):
    if tur == 0:
        ax.add_patch(Polygon([(cx, cy + 0.62), (cx - 0.67, cy - 0.50),
                              (cx + 0.67, cy - 0.50)],
                             closed=True, facecolor=MAVI, edgecolor="none", zorder=4))
    elif tur == 1:
        ax.add_patch(Rectangle((cx - 0.50, cy - 0.50), 1.0, 1.0,
                               facecolor=MAVI, edgecolor="none", zorder=4))
    else:
        ax.add_patch(Circle((cx, cy), 0.55, facecolor=MAVI, edgecolor="none", zorder=4))


def kur():
    fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, G)
    ax.set_ylim(0, Y)
    ax.set_aspect("equal")
    ax.axis("off")

    x = M
    for i, tur in enumerate(DUZEN):
        bos = tur is None
        y = (Y - CELL) / 2
        ax.add_patch(FancyBboxPatch(
            (x, y), CELL, CELL,
            boxstyle="round,pad=0.02,rounding_size=0.15",
            linewidth=1.4,
            edgecolor=LAC if bos else KENAR,
            facecolor="white" if bos else ZEMIN,
            linestyle=(0, (4, 3)) if bos else "solid",
            zorder=2))
        cx, cy = x + CELL / 2, y + CELL / 2
        if bos:
            ax.text(cx, cy, "?", ha="center", va="center",
                    fontsize=40, color=LAC, fontweight="bold", zorder=4)
        else:
            sekil(ax, tur, cx, cy)
        x += CELL + GAP
        if i in (2, 5):
            x += GRUP_ARA
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    if 0.67 > CELL / 2 - 0.15:
        print("TAŞIYOR: şekil hücreye sığmıyor")
        sorun += 1
    t = ax.text(0, 0, "?", fontsize=40, fontweight="bold")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x1, y1), (x2, y2) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    if (x2 - x1) > CELL - 0.4 or (y2 - y1) > CELL - 0.4:
        print("TAŞIYOR: soru işareti hücreye sığmıyor")
        sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-zeka-bulmacasi-yatay.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
