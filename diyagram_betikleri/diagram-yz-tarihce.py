# 12. hafta: yapay zekânın kısa tarihçesi — 1956 · 1959 · 2006 · 2022.
# Yatay zaman çizelgesi, dört durak: yapay zekâ, makine öğrenmesi,
# derin öğrenme ve üretici yapay zekâ.
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-yz-tarihce.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-yz-tarihce.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-12-yapay-zeka-okuryazarligi/gorseller/diagram-yz-tarihce.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8); başlık ders notunda şekil
# altyazısı, sunuda slayt başlığı olarak basılır. Yazı boyutları, görsel
# slaytta ~%58 küçültülerek basıldığı için büyük tutulur.

import sys
import textwrap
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

G, Y = 22.0, 7.0
M, ARA = 0.3, 0.3
N = 4
KUTU_W = (G - 2 * M - (N - 1) * ARA) / N
KUTU_Y, KUTU_H = 0.4, 4.7
CIZGI_Y = 5.75

YIL_FS, BASLIK_FS, GOVDE_FS = 26, 18, 13.5
IC_PAY = 0.35
SATIR_BASLIK, SATIR_GOVDE = 11, 15
BASLIK_ADIM, GOVDE_ADIM = 0.78, 0.62

# (yıl, alan, kısa açıklama)
DURAKLAR = [
    ("1956", "Yapay zekâ", "Terim doğdu (Dartmouth Konferansı)"),
    ("1959", "Makine öğrenmesi", "Arthur Samuel'in dama programı"),
    ("2006", "Derin öğrenme", "Çok katmanlı yapay sinir ağları"),
    ("2022", "Üretici yapay zekâ", "ChatGPT ile geniş kitlelere ulaştı"),
]


def sar(metin, gen):
    return textwrap.wrap(metin, gen)


def merkezler():
    return [M + KUTU_W / 2 + i * (KUTU_W + ARA) for i in range(N)]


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

    xs = merkezler()
    # zaman çizgisi + ok ucu
    ax.plot([xs[0], xs[-1]], [CIZGI_Y, CIZGI_Y], color=MAVI, lw=3.2,
            zorder=1, solid_capstyle="round")
    ax.plot([xs[-1], xs[-1] + 0.5], [CIZGI_Y, CIZGI_Y], color=MAVI, lw=3.2, zorder=1)
    ax.plot(xs[-1] + 0.5, CIZGI_Y, marker=">", ms=10, color=MAVI, zorder=1)

    for (yil, ad, detay), x in zip(DURAKLAR, xs):
        # yıl (çizginin üstünde)
        ax.text(x, CIZGI_Y + 0.3, yil, ha="center", va="bottom",
                fontsize=YIL_FS, fontweight="bold", color=LAC, zorder=4)
        # düğüm
        ax.plot([x], [CIZGI_Y], marker="o", ms=18, color=LAC, zorder=3)
        ax.plot([x], [CIZGI_Y], marker="o", ms=7, color="white", zorder=4)

        # kart
        ax.add_patch(FancyBboxPatch((x - KUTU_W / 2, KUTU_Y), KUTU_W, KUTU_H,
                     boxstyle="round,pad=0.02,rounding_size=0.2",
                     linewidth=1.8, edgecolor=LAC, facecolor=ZEMIN, zorder=2))

        ust = KUTU_Y + KUTU_H - 0.5
        baslik = sar(ad, SATIR_BASLIK)
        for j, s in enumerate(baslik):
            ax.text(x, ust - j * BASLIK_ADIM, s, ha="center", va="center",
                    fontsize=BASLIK_FS, fontweight="bold", color=LAC, zorder=3)
        govde_bas = ust - len(baslik) * BASLIK_ADIM - 0.42
        for j, s in enumerate(sar(detay, SATIR_GOVDE)):
            ax.text(x, govde_bas - j * GOVDE_ADIM, s, ha="center", va="center",
                    fontsize=GOVDE_FS, color=GRI, zorder=3)
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    sinir = KUTU_W - 2 * IC_PAY
    for yil, ad, detay in DURAKLAR:
        baslik = sar(ad, SATIR_BASLIK)
        govde = sar(detay, SATIR_GOVDE)
        for metin, fs, bold in [(s, BASLIK_FS, True) for s in baslik] + \
                [(s, GOVDE_FS, False) for s in govde]:
            g = metin_olc(fig, ax, metin, fs, bold)
            if g > sinir:
                print(f"YATAY TAŞMA: {g:.2f} > {sinir:.2f}  ({metin})")
                sorun += 1
        gerekli = len(baslik) * BASLIK_ADIM + len(govde) * GOVDE_ADIM + 1.0
        if gerekli > KUTU_H:
            print(f"DIKEY TAŞMA: {ad} — gereken {gerekli:.2f} > kutu {KUTU_H:.2f}")
            sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-yz-tarihce.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
