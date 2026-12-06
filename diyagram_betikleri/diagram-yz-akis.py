# 12. hafta: yapay zekâ nasıl öğrenir — veri → model → eğitim → çıktı.
# Yatay akış: VERİ, MODEL, EĞİTİM adımları; sonuçta ÇIKTI (tahmin).
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-yz-akis.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-yz-akis.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-12-yapay-zeka-okuryazarligi/gorseller/diagram-yz-akis.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8). Eski sürümde en üstte
# "YAPAY ZEKÂ NASIL 'ÖĞRENİR'" başlık bandı vardı; başlık ders notunda şekil
# altyazısı, sunuda slayt başlığı olarak iki kez basıldığı için kaldırıldı.
# ÇIKTI kutusu "sonuç" olduğunu göstermek için farklı (mavi) zeminde basılır.

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-12-yapay-zeka-okuryazarligi" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
ACIK = "#DCE7F5"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 18.0, 4.0
M = 0.4
KUTU_H = 2.4
Y0 = (Y - KUTU_H) / 2
ARA = 0.9
KUTU_W = (G - 2 * M - 3 * ARA) / 4

BASLIK_FS, GOVDE_FS = 12.5, 9.5
IC_PAY = 0.35

# (başlık, [alt satırlar], sonuç mu?)
ADIMLAR = [
    ("VERİ", ["örnekler", "(binlerce)"], False),
    ("MODEL", ["desenleri", "bulur"], False),
    ("EĞİTİM", ["hatalarını", "düzeltir"], False),
    ("ÇIKTI", ["tahmin"], True),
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
    for i, (baslik, altlar, sonuc) in enumerate(ADIMLAR):
        x = M + i * (KUTU_W + ARA)
        kenar = MAVI if sonuc else LAC
        zemin = ACIK if sonuc else ZEMIN
        ax.add_patch(FancyBboxPatch((x, Y0), KUTU_W, KUTU_H,
                     boxstyle="round,pad=0.02,rounding_size=0.16",
                     linewidth=1.8, edgecolor=kenar, facecolor=zemin, zorder=2))
        cx = x + KUTU_W / 2
        cy = Y0 + KUTU_H / 2
        ax.text(cx, cy + 0.45, baslik, ha="center", va="center",
                fontsize=BASLIK_FS, color=kenar, fontweight="bold", zorder=3)
        for j, satir in enumerate(altlar):
            ax.text(cx, cy - 0.18 - j * 0.5, satir, ha="center", va="center",
                    fontsize=GOVDE_FS, color=GRI, zorder=3)
        if i < len(ADIMLAR) - 1:
            ax.add_patch(FancyArrowPatch((x + KUTU_W + 0.1, Y / 2),
                                         (x + KUTU_W + ARA - 0.1, Y / 2),
                                         arrowstyle="-|>", mutation_scale=17,
                                         linewidth=2.2, color=MAVI, zorder=3))
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    sinir = KUTU_W - 2 * IC_PAY
    for baslik, altlar, _ in ADIMLAR:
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

cikti = HEDEF / "diagram-yz-akis.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
