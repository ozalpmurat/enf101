# 13. hafta: dürüstlük sınırı (12 cm basım genişliğine göre çizim).
# Kullanım: python3 diyagram_betikleri/diagram-durustluk-siniri.py [--kontrol]
# Çıktı: hafta-13-uretici-yapay-zeka/gorseller/diagram-durustluk-siniri.png

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-13-uretici-yapay-zeka" / "gorseller"

MAVI = "#2E74B5"
GRI = "#595959"
KIRMIZI = "#9E2B2B"

plt.rcParams["font.family"] = "DejaVu Sans"
G, Y = 12.2, 4.8
KUTU_W, BOSLUK, SOL_X = 3.88, 0.18, 0.14
KUTU_Y, KUTU_H, BASLIK_H = 0.28, 4.20, 0.72
BASLIK_FS, ORNEK_FS, IC_PAY = 9.6, 8.0, 0.30

BOLGELER = [
    ("UYGUN", MAVI, [
        "Anlamak için\nsormak",
        "Farklı açıklama\nistemek",
        "Kendi metnini\ndüzeltmek",
    ]),
    ("UYGUN DEĞİL", GRI, [
        "Ödevi yazdırmak",
        "Kaynaksız çeviri\nyaptırmak",
    ]),
    ("İNTİHAL", KIRMIZI, [
        "Üretileni kendi\nişiniz gibi sunmak",
        "Kaynağı belirtmeden\nteslim etmek",
    ]),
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

for i, (ad, renk, ornekler) in enumerate(BOLGELER):
    x = SOL_X + i * (KUTU_W + BOSLUK)
    ax.add_patch(FancyBboxPatch((x, KUTU_Y), KUTU_W, KUTU_H,
                 boxstyle="round,pad=0.02,rounding_size=0.09",
                 linewidth=1.4, edgecolor=renk, facecolor="white", zorder=2))
    ax.add_patch(FancyBboxPatch((x, KUTU_Y + KUTU_H - BASLIK_H), KUTU_W, BASLIK_H,
                 boxstyle="round,pad=0.02,rounding_size=0.09",
                 linewidth=0, facecolor=renk, zorder=3))
    ax.text(x + KUTU_W / 2, KUTU_Y + KUTU_H - BASLIK_H / 2 + 0.02, ad,
            ha="center", va="center", fontsize=BASLIK_FS, color="white",
            fontweight="bold", zorder=4)
    y = KUTU_Y + KUTU_H - BASLIK_H - 0.55
    for ornek in ornekler:
        ax.plot([x + IC_PAY + 0.06], [y], marker="o", markersize=3.0,
                color=renk, zorder=3, clip_on=False)
        for j, satir in enumerate(ornek.split("\n")):
            ax.text(x + IC_PAY + 0.28, y - j * 0.34, satir, ha="left",
                    va="center", fontsize=ORNEK_FS, color="#222222", zorder=3)
        y -= 0.34 * (ornek.count("\n") + 1) + 0.28

if "--kontrol" in sys.argv:
    sorun = 0
    for ad, _, ornekler in BOLGELER:
        if olc(fig, ax, ad, BASLIK_FS, True) > KUTU_W - 0.4:
            print("TAŞIYOR başlık:", ad)
            sorun += 1
        for ornek in ornekler:
            for satir in ornek.split("\n"):
                if olc(fig, ax, satir, ORNEK_FS) > KUTU_W - 2 * IC_PAY - 0.3:
                    print("TAŞIYOR:", satir)
                    sorun += 1
    print(f"şema: {len(BOLGELER)} bölge, {G} cm")
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-durustluk-siniri.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
