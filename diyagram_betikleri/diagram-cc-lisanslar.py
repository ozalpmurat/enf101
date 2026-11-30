# 11. hafta: Creative Commons — dört koşul ve kombine edilmeleri.
# BY (Atıf) · SA (Aynı lisansla paylaş) · NC (Ticari kullanım yok) · ND (Değiştirme yok).
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-cc-lisanslar.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-cc-lisanslar.py --kontrol  # yazı denetimi
#
# Çıktı: hafta-11-kisisel-veriler-etik/gorseller/diagram-cc-lisanslar.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8).

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-11-kisisel-veriler-etik" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
BANT = "#DCE7F5"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 18.0, 5.4
M = 0.5
KUTU_W = 3.75
ARA = (G - 2 * M - 4 * KUTU_W) / 3
KUTU_H = 3.2
KUTU_Y = 1.75

BANT_X, BANT_W, BANT_H, BANT_Y = 0.5, G - 1.0, 1.0, 0.35

KOD_FS, AD_FS, BANT_FS = 15, 10.5, 10
IC_PAY = 0.3

# (kısaltma, Türkçe ad — iki satır olabilir)
KOSULLAR = [
    ("BY", "Atıf"),
    ("SA", "Aynı lisansla\npaylaş"),
    ("NC", "Ticari\nkullanım yok"),
    ("ND", "Değiştirme\nyok"),
]
BANT_METIN = "Yaygın örnek: CC BY — yalnızca atıf yeter.  Tüm haklardan feragat: CC0 (kamu malı)."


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
    for i, (kod, ad) in enumerate(KOSULLAR):
        x = M + i * (KUTU_W + ARA)
        ax.add_patch(FancyBboxPatch((x, KUTU_Y), KUTU_W, KUTU_H,
                     boxstyle="round,pad=0.02,rounding_size=0.16",
                     linewidth=1.6, edgecolor=MAVI, facecolor=ZEMIN, zorder=2))
        ax.text(x + KUTU_W / 2, KUTU_Y + KUTU_H - 0.75, kod, ha="center", va="center",
                fontsize=KOD_FS, color=MAVI, fontweight="bold", zorder=3)
        ax.text(x + KUTU_W / 2, KUTU_Y + 0.95, ad, ha="center", va="center",
                fontsize=AD_FS, color=LAC, linespacing=1.4, zorder=3)
    ax.add_patch(FancyBboxPatch((BANT_X, BANT_Y), BANT_W, BANT_H,
                 boxstyle="round,pad=0.02,rounding_size=0.12",
                 linewidth=0, facecolor=BANT, zorder=1))
    ax.text(G / 2, BANT_Y + BANT_H / 2, BANT_METIN, ha="center", va="center",
            fontsize=BANT_FS, color=LAC, zorder=3)
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    kutu_sinir = KUTU_W - 2 * IC_PAY
    for kod, ad in KOSULLAR:
        for metin, fs, bold in ((kod, KOD_FS, True),
                                *[(s, AD_FS, False) for s in ad.split("\n")]):
            g = metin_olc(fig, ax, metin, fs, bold)
            if g > kutu_sinir:
                print(f"TAŞIYOR  kutu: {g:.2f} > {kutu_sinir:.2f}  ({metin})")
                sorun += 1
    g = metin_olc(fig, ax, BANT_METIN, BANT_FS, False)
    if g > BANT_W - 0.8:
        print(f"TAŞIYOR  bant: {g:.2f} > {BANT_W - 0.8:.2f}")
        sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-cc-lisanslar.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
