# 11. hafta: dijital ayak izi — üç kart.
# Aktif iz · Pasif iz · Sonuç.
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-ayakizi.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-ayakizi.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-11-kisisel-veriler-etik/gorseller/diagram-ayakizi.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8): başlık ders notunda şekil
# altyazısı, sunuda slayt başlığıdır. Metinler ders notundaki iki satırlı
# tabloyu ve "üç özellik" listesini izler.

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
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 18.0, 4.4
M = 0.5
ARA = 0.7
KUTU_W = (G - 2 * M - 2 * ARA) / 3
KUTU_H = 3.2
Y0 = (Y - KUTU_H) / 2

BASLIK_FS, ALT_FS, GOVDE_FS = 12.5, 9.5, 9.5
IC_PAY = 0.35

# (başlık, üst satır, alt satır)
KARTLAR = [
    ("AKTİF İZ", "bilerek paylaştıklarınız", "(paylaşım, yorum, üyelik)"),
    ("PASİF İZ", "kendiliğinden toplananlar", "(konum, çerez, tarama)"),
    ("SONUÇ", "kalıcı, aranabilir,", "birleştirilebilir"),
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
    for i, (baslik, ust, alt) in enumerate(KARTLAR):
        x = M + i * (KUTU_W + ARA)
        kenar = LAC if i < 2 else MAVI
        ax.add_patch(FancyBboxPatch((x, Y0), KUTU_W, KUTU_H,
                     boxstyle="round,pad=0.02,rounding_size=0.16",
                     linewidth=1.6, edgecolor=kenar, facecolor=ZEMIN, zorder=2))
        cy = Y0 + KUTU_H / 2
        ax.text(x + KUTU_W / 2, cy + 0.85, baslik, ha="center", va="center",
                fontsize=BASLIK_FS, color=kenar, fontweight="bold", zorder=3)
        ax.text(x + KUTU_W / 2, cy - 0.05, ust, ha="center", va="center",
                fontsize=GOVDE_FS, color=LAC, zorder=3)
        ax.text(x + KUTU_W / 2, cy - 0.75, alt, ha="center", va="center",
                fontsize=GOVDE_FS, color=GRI, zorder=3)
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    sinir = KUTU_W - 2 * IC_PAY
    for baslik, ust, alt in KARTLAR:
        for metin, fs, bold in ((baslik, BASLIK_FS, True),
                                (ust, GOVDE_FS, False), (alt, GOVDE_FS, False)):
            g = metin_olc(fig, ax, metin, fs, bold)
            if g > sinir:
                print(f"TAŞIYOR: {g:.2f} > {sinir:.2f}  ({metin})")
                sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-ayakizi.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
