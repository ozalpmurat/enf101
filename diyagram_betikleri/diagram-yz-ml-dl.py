# 12. hafta: yapay zekâ, makine öğrenmesi ve derin öğrenme iç içedir.
# Renkli kapsama şeması: AI (mavi) ⊃ ML (yeşil) ⊃ DL (pembe).
# Her katmanın yöntemleri kendi içinde küçük beyaz kutularda durur.
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-yz-ml-dl.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-yz-ml-dl.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-12-yapay-zeka-okuryazarligi/gorseller/diagram-yz-ml-dl.png
#
# Şemanın içine ayrıca başlık yazılmaz (AGENTS.md §8); katman adları şemanın
# kendi parçasıdır.

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-12-yapay-zeka-okuryazarligi" / "gorseller"

AI_EDGE, AI_FILL, AI_TEXT = "#3A5A82", "#EDF3FA", "#1F3864"
ML_EDGE, ML_FILL, ML_TEXT = "#6F8F63", "#EDF4E9", "#3F5B37"
DL_EDGE, DL_FILL, DL_TEXT = "#9A6A78", "#F7EEF1", "#6E4350"
TEXT = "#333333"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 20.0, 10.5
KUCUK_FS = 9.5
NOT_FS = 8.5

# (x, y, w, h, kenar, zemin, başlık, başlık punto, başlık x, başlık y)
BUYUK = [
    (0.3, 0.3, 19.4, 9.9, AI_EDGE, AI_FILL, "YAPAY ZEKÂ (AI)", 14.0, 0.8, 9.90),
    (6.4, 1.3, 12.9, 8.5, ML_EDGE, ML_FILL, "MAKİNE ÖĞRENMESİ (ML)", 12.5, 6.9, 9.50),
    (11.2, 2.3, 7.7, 6.8, DL_EDGE, DL_FILL, "DERİN ÖĞRENME (DL)", 11.0, 11.7, 8.80),
]

# (satırlar, x, y, w, h, kenar)
KUCUK = [
    (["Kural Tabanlı", "Sistemler"], 1.0, 6.8, 3.8, 1.2, AI_EDGE),
    (["Uzman Sistemler"], 1.0, 4.9, 3.8, 1.2, AI_EDGE),
    (["Karar Ağaçları"], 6.9, 7.4, 3.9, 1.1, ML_EDGE),
    (["Destek Vektör", "Makineleri"], 6.9, 5.8, 3.9, 1.3, ML_EDGE),
    (["Regresyon"], 6.9, 4.2, 3.9, 1.1, ML_EDGE),
    (["Yapay Sinir", "Ağları"], 13.1, 7.4, 3.9, 0.95, DL_EDGE),
    (["CNN"], 13.1, 6.1, 3.9, 0.95, DL_EDGE),
    (["RNN"], 13.1, 4.8, 3.9, 0.95, DL_EDGE),
    (["Transformer"], 13.1, 3.5, 3.9, 0.95, DL_EDGE),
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

    for x, y, w, h, kenar, zemin, ad, fs, ad_x, ad_y in BUYUK:
        ax.add_patch(FancyBboxPatch((x, y), w, h,
                     boxstyle="round,pad=0.02,rounding_size=0.3",
                     linewidth=2.5, edgecolor=kenar, facecolor=zemin, zorder=2))
        ax.text(ad_x, ad_y, ad, ha="left", va="center",
                fontsize=fs, color=kenar, fontweight="bold", zorder=3)

    for satirlar, x, y, w, h, kenar in KUCUK:
        ax.add_patch(FancyBboxPatch((x, y), w, h,
                     boxstyle="round,pad=0.02,rounding_size=0.08",
                     linewidth=1.2, edgecolor=kenar, facecolor="white", zorder=3))
        for i, satir in enumerate(satirlar):
            ax.text(x + w / 2,
                    y + h / 2 + (len(satirlar) - 1) * 0.23 - i * 0.46,
                    satir, ha="center", va="center",
                    fontsize=KUCUK_FS, color=TEXT, zorder=4)

    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    for x, y, w, h, _, _, ad, fs, _, _ in BUYUK:
        g = metin_olc(fig, ax, ad, fs, True)
        if g > w - 1.0:
            print(f"TAŞIYOR: {g:.2f} > {w - 1.0:.2f}  ({ad})")
            sorun += 1
    for satirlar, x, y, w, h, _ in KUCUK:
        for satir in satirlar:
            g = metin_olc(fig, ax, satir, KUCUK_FS, False)
            if g > w - 0.4:
                print(f"TAŞIYOR: {g:.2f} > {w - 0.4:.2f}  ({satir})")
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
