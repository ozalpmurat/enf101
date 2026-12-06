# 12. hafta: yapay zekâ, makine öğrenmesi ve derin öğrenme iç içedir.
# İç içe üç dikdörtgen: Yapay Zekâ ⊃ Makine Öğrenmesi ⊃ Derin Öğrenme.
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-yz-ml-dl.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-yz-ml-dl.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-12-yapay-zeka-okuryazarligi/gorseller/diagram-yz-ml-dl.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8). Her katmanın adı kendi
# şeridinde durur; kapsama ilişkisi (her derin öğrenme bir makine öğrenmesidir,
# her makine öğrenmesi bir yapay zekâdır; tersi doğru değildir) ders notunda
# metinle verilir.

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-12-yapay-zeka-okuryazarligi" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
GRI = "#595959"
ZEMIN = "#EDF2F9"
ACIK = "#DCE7F5"
DERIN = "#C7D8EC"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 13.5, 8.0

# (x, y, w, h, kenar, zemin)
KATMANLAR = [
    (0.5, 0.5, 12.5, 7.0, LAC, ZEMIN),
    (1.7, 1.5, 10.1, 5.0, MAVI, ACIK),
    (2.9, 2.5, 7.7, 3.0, MAVI, DERIN),
]

FS = [15, 13.5, 12]


def metin_olc(fig, ax, metin, fs, bold):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x1, _), (x2, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    return x2 - x1


def kur():
    fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, G)
    ax.set_ylim(0, Y)
    ax.axis("off")
    adlar = ["Yapay Zekâ", "Makine Öğrenmesi", "Derin Öğrenme"]
    for (x, y, w, h, kenar, zemin), ad, fs in zip(KATMANLAR, adlar, FS):
        ax.add_patch(FancyBboxPatch((x, y), w, h,
                     boxstyle="round,pad=0.02,rounding_size=0.3",
                     linewidth=2.0, edgecolor=kenar, facecolor=zemin, zorder=2))
        ax.text(x + w / 2, y + h - 0.62, ad, ha="center", va="center",
                fontsize=fs, color=kenar, fontweight="bold", zorder=3)
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    adlar = ["Yapay Zekâ", "Makine Öğrenmesi", "Derin Öğrenme"]
    for (x, y, w, h, kenar, _), ad, fs in zip(KATMANLAR, adlar, FS):
        g = metin_olc(fig, ax, ad, fs, True)
        if g > w - 2.0:
            print(f"TAŞIYOR: {g:.2f} > {w - 2.0:.2f}  ({ad})")
            sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-yz-ml-dl.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
