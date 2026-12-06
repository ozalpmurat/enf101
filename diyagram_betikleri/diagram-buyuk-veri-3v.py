# 12. hafta: büyük verinin üç boyutu — hacim, hız, çeşitlilik.
# Üç kart: HACİM, HIZ, ÇEŞİTLİLİK.
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-buyuk-veri-3v.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-buyuk-veri-3v.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-12-yapay-zeka-okuryazarligi/gorseller/diagram-buyuk-veri-3v.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8). Kart başlıkları (HACİM, HIZ,
# ÇEŞİTLİLİK) bölüm etiketidir, şekil başlığı değildir. Üç kart ders notundaki
# "çok, hızlı ve çeşitli" ifadesini açar.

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
ZEMIN = "#EDF2F9"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 18.0, 4.6
M, ARA = 0.4, 0.5
KUTU_W = (G - 2 * M - 2 * ARA) / 3
KUTU_H, KUTU_Y = 3.4, 0.6

BASLIK_FS, GOVDE_FS = 14, 10.5
IC_PAY = 0.35

KARTLAR = [
    ("HACİM", ["çok miktarda veri"]),
    ("HIZ", ["hızlı akan veri"]),
    ("ÇEŞİTLİLİK", ["farklı türde veri"]),
]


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
    for i, (baslik, altlar) in enumerate(KARTLAR):
        x = M + i * (KUTU_W + ARA)
        ax.add_patch(FancyBboxPatch((x, KUTU_Y), KUTU_W, KUTU_H,
                     boxstyle="round,pad=0.02,rounding_size=0.16",
                     linewidth=1.7, edgecolor=LAC, facecolor=ZEMIN, zorder=2))
        cx, cy = x + KUTU_W / 2, KUTU_Y + KUTU_H / 2
        ax.text(cx, cy + 0.5, baslik, ha="center", va="center",
                fontsize=BASLIK_FS, color=LAC, fontweight="bold", zorder=3)
        for j, satir in enumerate(altlar):
            ax.text(cx, cy - 0.35 - j * 0.55, satir, ha="center", va="center",
                    fontsize=GOVDE_FS, color=GRI, zorder=3)
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    sinir = KUTU_W - 2 * IC_PAY
    for baslik, altlar in KARTLAR:
        for metin, fs, bold in [(baslik, BASLIK_FS, True)] + \
                [(s, GOVDE_FS, False) for s in altlar]:
            g = metin_olc(fig, ax, metin, fs, bold)
            if g > sinir:
                print(f"TAŞIYOR: {g:.2f} > {sinir:.2f}  ({metin})")
                sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-buyuk-veri-3v.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
