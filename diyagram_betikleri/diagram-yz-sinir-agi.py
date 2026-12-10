# 12. hafta: yapay sinir ağı — girdi katmanı, gizli katmanlar, çıktı katmanı.
# Basit katman şeması; ağırlık, geri yayılım, aktivasyon gibi iç ayrıntılara
# girmez (AGENTS.md §9). Amaç, "çok katmanlı yapay sinir ağı" terimini görselleştirmek.
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-yz-sinir-agi.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-yz-sinir-agi.py --kontrol  # etiket denetimi
#
# Çıktı: hafta-12-yapay-zeka-okuryazarligi/gorseller/diagram-yz-sinir-agi.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8); başlık ders notunda şekil
# altyazısı, sunuda slayt başlığı olarak basılır.

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-12-yapay-zeka-okuryazarligi" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
BAG = "#C7CEDA"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 18.0, 7.6
R = 0.32
YMERKEZ = 4.5
ADIM = 0.95

# (x, düğüm sayısı, renk)
KATMANLAR = [(2.6, 3, LAC), (6.9, 4, LAC), (11.2, 4, LAC), (15.5, 2, MAVI)]
# (x, etiket, hizalama)
ETIKETLER = [
    (2.6, "Girdi\n(veri)", "center"),
    (9.05, "Gizli katmanlar", "center"),
    (15.5, "Çıktı\n(tahmin)", "center"),
]
ETIKET_FS = 12


def dugumler(x, k):
    return [(x, YMERKEZ + ADIM * (k - 1) / 2 - i * ADIM) for i in range(k)]


def metin_olc(fig, ax, metin, fs):
    t = ax.text(0, 0, metin, fontsize=fs)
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

    konum = [dugumler(x, k) for x, k, _ in KATMANLAR]

    # bağlantı çizgileri (komşu katmanlar arası, ince ve açık)
    for a, b in zip(konum, konum[1:]):
        for (xa, ya) in a:
            for (xb, yb) in b:
                ax.plot([xa, xb], [ya, yb], color=BAG, lw=0.8, zorder=1)

    # düğümler
    for (x, k, renk), dug in zip(KATMANLAR, konum):
        for (dx, dy) in dug:
            ax.add_patch(Circle((dx, dy), R, facecolor=renk, edgecolor="white",
                                 linewidth=1.2, zorder=3))

    # etiketler (düğümlerin altında)
    for x, ad, ha in ETIKETLER:
        ax.text(x, 1.5, ad, ha=ha, va="center", fontsize=ETIKET_FS, color=GRI)
    return fig, ax, konum


def kontrol(fig, ax, konum):
    sorun = 0
    # etiket genişlikleri ve taşma/çakışma denetimi
    aralik = []
    for x, ad, ha in ETIKETLER:
        tek = ad.replace("\n", " ")
        g = metin_olc(fig, ax, tek, ETIKET_FS)
        sol, sag = x - g / 2, x + g / 2
        aralik.append((x, sol, sag, tek))
        if sol < 0.2 or sag > G - 0.2:
            print(f"TAŞIYOR: {tek}  [{sol:.2f},{sag:.2f}]")
            sorun += 1
    aralik.sort()
    for (x1, _, s1, a1), (x2, l2, _, a2) in zip(aralik, aralik[1:]):
        if l2 < s1 + 0.2:
            print(f"ÇAKIŞIYOR: «{a1}» ile «{a2}»")
            sorun += 1
    print("kontrol: " + ("SORUN VAR" if sorun else "temiz"))
    return sorun


fig, ax, konum = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax, konum) else 0)

cikti = HEDEF / "diagram-yz-sinir-agi.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
