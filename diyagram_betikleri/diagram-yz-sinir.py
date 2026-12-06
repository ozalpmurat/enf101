# 12. hafta: yapay zekâ — ne yapabilir, ne yapamaz.
# İki panel: "YAPABİLİR" (yeşil) ve "YAPAMAZ" (kırmızı), her biri dört madde.
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-yz-sinir.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-yz-sinir.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-12-yapay-zeka-okuryazarligi/gorseller/diagram-yz-sinir.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8): başlık ders notunda şekil
# altyazısı, sunuda slayt başlığıdır. Mavi lacivert zemin yerine burada
# YAPABİLİR/YAPAMAZ için yeşil/kırmızı kullanılır. Madde imi işareti simge
# değil, düz madde noktasıdır; simge yerine söz kuralına (AGENTS.md §9) uyar.
# Dört satır ders notundaki "Yapabilir/Yapamaz" tablosunun tamamını taşır.

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-12-yapay-zeka-okuryazarligi" / "gorseller"

YESIL_K = "#2E6B3E"
YESIL_Z = "#E3F2E6"
KIRMIZI_K = "#9E2B2B"
KIRMIZI_Z = "#F3DEDE"
LAC = "#1F3864"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 18.0, 6.2
M, ARA = 0.4, 0.6
PANEL_W = (G - 2 * M - ARA) / 2
PANEL_H, PANEL_Y = Y - 2 * M, M
BANT_H = 1.0

BASLIK_FS, MADDE_FS = 13, 11
IC_PAY = 0.35

YAPABILIR = ["Desen bulur, sınıflandırır", "Özetler, çevirir, üretir",
             "Çok hızlı işler", "Çok veriyi işler"]
YAPAMAZ = ["Nedenini anlamaz", "Her zaman doğru değildir",
           "Sorumluluk almaz", "Bağlamı tam kavramaz"]


def metin_olc(fig, ax, metin, fs, bold):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x1, _), (x2, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    return x2 - x1


def panel(ax, x, baslik, renk, zemin, maddeler):
    ax.add_patch(FancyBboxPatch((x, PANEL_Y), PANEL_W, PANEL_H,
                 boxstyle="round,pad=0.02,rounding_size=0.16",
                 linewidth=1.8, edgecolor=renk, facecolor=zemin, zorder=2))
    ax.text(x + PANEL_W / 2, PANEL_Y + PANEL_H - BANT_H / 2, baslik,
            ha="center", va="center", fontsize=BASLIK_FS, color=renk,
            fontweight="bold", zorder=3)
    ust = PANEL_Y + PANEL_H - BANT_H - 0.55
    for i, madde in enumerate(maddeler):
        y = ust - i * 0.98
        ax.text(x + 0.65, y, "•", ha="left", va="center", fontsize=MADDE_FS + 2,
                color=renk, fontweight="bold", zorder=3)
        ax.text(x + 1.0, y, madde, ha="left", va="center", fontsize=MADDE_FS,
                color=LAC, zorder=3)


def kur():
    fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, G)
    ax.set_ylim(0, Y)
    ax.axis("off")
    panel(ax, M, "YAPABİLİR", YESIL_K, YESIL_Z, YAPABILIR)
    panel(ax, M + PANEL_W + ARA, "YAPAMAZ", KIRMIZI_K, KIRMIZI_Z, YAPAMAZ)
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    sinir = PANEL_W - 1.0 - IC_PAY
    for maddeler in (YAPABILIR, YAPAMAZ):
        for madde in maddeler:
            g = metin_olc(fig, ax, madde, MADDE_FS, False)
            if g > sinir:
                print(f"TAŞIYOR: {g:.2f} > {sinir:.2f}  ({madde})")
                sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-yz-sinir.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
