# 11. hafta: telif ve lisans — üç basamak.
# Telifli · Creative Commons · Kamu malı (CC0).
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-lisans.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-lisans.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-11-kisisel-veriler-etik/gorseller/diagram-lisans.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8). Metinler ders notundaki
# üç satırlı tabloyu izler.

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-11-kisisel-veriler-etik" / "gorseller"

KIRMIZI = "#9E2B2B"
KIRMIZI_Z = "#F3DEDE"
LAC = "#1F3864"
LAC_Z = "#EDF2F9"
YESIL = "#2E6B3E"
YESIL_Z = "#E3F2E6"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 18.0, 4.6
M = 0.5
ARA = 0.7
KUTU_W = (G - 2 * M - 2 * ARA) / 3
KUTU_H = 3.4
Y0 = (Y - KUTU_H) / 2

BASLIK_FS, GOVDE_FS = 11.5, 10
IC_PAY = 0.35

# (başlık, alt satır, kenar rengi, zemin rengi)
KARTLAR = [
    ("Telifli", "tüm hakları saklı\nizin gerekir", KIRMIZI, KIRMIZI_Z),
    ("Creative Commons", "bazı haklar saklı\nşartlı kullanım", LAC, LAC_Z),
    ("Kamu malı (CC0)", "haklarından feragat\nserbest kullanım", YESIL, YESIL_Z),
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
    for i, (baslik, alt, kenar, zemin) in enumerate(KARTLAR):
        x = M + i * (KUTU_W + ARA)
        ax.add_patch(FancyBboxPatch((x, Y0), KUTU_W, KUTU_H,
                     boxstyle="round,pad=0.02,rounding_size=0.18",
                     linewidth=1.8, edgecolor=kenar, facecolor=zemin, zorder=2))
        cy = Y0 + KUTU_H / 2
        ax.text(x + KUTU_W / 2, cy + 0.72, baslik, ha="center", va="center",
                fontsize=BASLIK_FS, color=kenar, fontweight="bold", zorder=3)
        ax.text(x + KUTU_W / 2, cy - 0.55, alt, ha="center", va="center",
                fontsize=GOVDE_FS, color=GRI, linespacing=1.4, zorder=3)
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    sinir = KUTU_W - 2 * IC_PAY
    for baslik, alt, _, _ in KARTLAR:
        for metin, fs, bold in [(baslik, BASLIK_FS, True),
                                *[(s, GOVDE_FS, False) for s in alt.split("\n")]]:
            g = metin_olc(fig, ax, metin, fs, bold)
            if g > sinir:
                print(f"TAŞIYOR: {g:.2f} > {sinir:.2f}  ({metin})")
                sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-lisans.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
