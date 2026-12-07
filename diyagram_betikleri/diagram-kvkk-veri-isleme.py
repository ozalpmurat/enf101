# 11. hafta: kişisel verinin işlenmesi — beş adım.
# Toplama → Kaydetme → Düzenleme → Paylaşma → Silme.
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-kvkk-veri-isleme.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-kvkk-veri-isleme.py --kontrol  # denetim
#
# Çıktı: hafta-11-kisisel-veriler-etik/gorseller/diagram-kvkk-veri-isleme.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8). Adımlar, ders notundaki
# "Veri işleme" tanımını (toplama, kaydetme, düzenleme, paylaşma, silme) izler.

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-11-kisisel-veriler-etik" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
GRI = "#595959"
YESIL_K = "#2E6B3E"
YESIL_Z = "#E3F2E6"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 18.0, 2.4
M = 0.45
KUTU_W, KUTU_H = 2.95, 1.8
ARA = (G - 2 * M - 5 * KUTU_W) / 4
Y0 = (Y - KUTU_H) / 2

ADIMLAR = ["Toplama", "Kaydetme", "Düzenleme", "Paylaşma", "Silme"]
ETIKET_FS = 10.5
IC_PAY = 0.3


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
    for i, ad in enumerate(ADIMLAR):
        x = M + i * (KUTU_W + ARA)
        son = (i == len(ADIMLAR) - 1)
        kenar = YESIL_K if son else LAC
        zemin = YESIL_Z if son else ZEMIN
        ax.add_patch(FancyBboxPatch((x, Y0), KUTU_W, KUTU_H,
                     boxstyle="round,pad=0.02,rounding_size=0.14",
                     linewidth=1.6, edgecolor=kenar, facecolor=zemin, zorder=2))
        ax.text(x + KUTU_W / 2, Y0 + KUTU_H / 2, ad, ha="center", va="center",
                fontsize=ETIKET_FS, color=kenar, fontweight="bold", zorder=3)
        if not son:
            ax.add_patch(FancyArrowPatch((x + KUTU_W + 0.08, Y / 2),
                                         (x + KUTU_W + ARA - 0.08, Y / 2),
                                         arrowstyle="-|>", mutation_scale=15,
                                         linewidth=2.0, color=MAVI, zorder=3))
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    sinir = KUTU_W - 2 * IC_PAY
    for ad in ADIMLAR:
        g = metin_olc(fig, ax, ad, ETIKET_FS, True)
        if g > sinir:
            print(f"TAŞIYOR: {g:.2f} > {sinir:.2f}  ({ad})")
            sorun += 1
    print(f"kontrol: kutu {KUTU_W:.2f} cm, aralık {ARA:.2f} cm — "
          + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-kvkk-veri-isleme.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
