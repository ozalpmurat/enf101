# 12. hafta: yapay zekâ nasıl öğrenir ve nasıl çalışır.
# İki aşama tek şemada:
#   1 EĞİTİM (süreç): ETİKETLİ VERİ → MODEL → TAHMİN → hatayı azalt → MODEL ...
#      Bu döngünün tekrarlanmasına eğitim denir.
#   2 ÇIKARIM: YENİ ÖRNEK → MODEL (eğitilmiş model) → TAHMİN
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-yz-akis.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-yz-akis.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-12-yapay-zeka-okuryazarligi/gorseller/diagram-yz-akis.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8).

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

G, Y = 18.0, 8.6
W, H = 3.5, 2.6
X = [2.95, 7.25, 11.55]
TOP_Y, BOT_Y = 5.5, 0.5
BASLIK_FS, GOVDE_FS = 12.5, 10.0
IC_PAY = 0.35

UST = [
    ("ETİKETLİ VERİ", ["örnekler"], False),
    ("MODEL", ["öğrenilen", "desenler"], False),
    ("TAHMİN", ["çıktı"], False),
]
ALT = [
    ("YENİ ÖRNEK", ["girdi"], True),
    ("MODEL", ["eğitilmiş", "model"], True),
    ("TAHMİN", ["(çıkarım)"], True),
]


def metin_olc(fig, ax, metin, fs, bold):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x1, _), (x2, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    return x2 - x1


def kutu(ax, x, y, baslik, altlar, sonuc):
    kenar = MAVI if sonuc else LAC
    zemin = ACIK if sonuc else ZEMIN
    ax.add_patch(FancyBboxPatch((x, y), W, H,
                 boxstyle="round,pad=0.02,rounding_size=0.16",
                 linewidth=1.8, edgecolor=kenar, facecolor=zemin, zorder=2))
    cx, cy = x + W / 2, y + H / 2
    fs_baslik = BASLIK_FS if len(baslik) <= 9 else (BASLIK_FS - 2.5 if len(baslik) >= 12 else BASLIK_FS - 1.5)
    ax.text(cx, cy + 0.85, baslik, ha="center", va="center",
            fontsize=fs_baslik, color=kenar, fontweight="bold", zorder=3)
    for j, satir in enumerate(altlar):
        ax.text(cx, cy + 0.15 - j * 0.5, satir, ha="center", va="center",
                fontsize=GOVDE_FS, color=GRI, zorder=3)


def oklar(ax, y):
    for i in range(2):
        ax.add_patch(FancyArrowPatch((X[i] + W + 0.08, y + H / 2),
                                     (X[i + 1] - 0.08, y + H / 2),
                                     arrowstyle="-|>", mutation_scale=17,
                                     linewidth=2.2, color=MAVI, zorder=3))


def kur():
    fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, G)
    ax.set_ylim(0, Y)
    ax.axis("off")

    for i, (baslik, altlar, sonuc) in enumerate(UST):
        kutu(ax, X[i], TOP_Y, baslik, altlar, sonuc)
    for i, (baslik, altlar, sonuc) in enumerate(ALT):
        kutu(ax, X[i], BOT_Y, baslik, altlar, sonuc)
    oklar(ax, TOP_Y)
    oklar(ax, BOT_Y)

    ax.text(0.5, 8.35, "1 · EĞİTİM", ha="left", va="center",
            fontsize=10.5, color=LAC, fontweight="bold", zorder=3)
    ax.text(0.5, 3.35, "2 · ÇIKARIM", ha="left", va="center",
            fontsize=10.5, color=LAC, fontweight="bold", zorder=3)

    # Eğitim döngüsü: tahmin, etiketle karşılaştırılır; model düzeltilir.
    ax.add_patch(FancyArrowPatch((X[2] + W - 0.35, TOP_Y - 0.05),
                                 (X[1] + 0.35, TOP_Y - 0.05),
                                 connectionstyle="arc3,rad=-0.15",
                                 arrowstyle="-|>", mutation_scale=14,
                                 linewidth=1.8, color=MAVI, zorder=3))
    ax.text((X[2] + X[1]) / 2 + W / 2, 4.62, "hatayı azalt",
            ha="center", va="center", fontsize=9.0, color=MAVI,
            fontweight="bold", zorder=3)

    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    sinir = W - 2 * IC_PAY
    for baslik, altlar, _ in UST + ALT:
        fs_baslik = BASLIK_FS if len(baslik) <= 9 else (BASLIK_FS - 2.5 if len(baslik) >= 12 else BASLIK_FS - 1.5)
        for metin, fs, bold in [(baslik, fs_baslik, True)] + \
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
