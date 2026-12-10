# 12. hafta: yapay sinir ağı — girdi, gizli katmanlar, çıktı okuması.
# Basit katman şeması; ağırlık, geri yayılım, aktivasyon gibi iç ayrıntılara
# girmez (AGENTS.md §9). Girdi bir görüntüdür ama etiket, girdinin görüntü,
# metin, ses gibi farklı veri türleri olabileceğini belirtir. Çıktıda iki olası
# okuma (mavi-siyah / beyaz-sarı) gösterilir — aynı verinin iki farklı okunuşu.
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
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-12-yapay-zeka-okuryazarligi" / "gorseller"
GORSEL = HEDEF / "foto-elbise.png"

LAC = "#1F3864"
MAVI = "#2E74B5"
BAG = "#C7CEDA"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 18.0, 7.6
R = 0.32
YMERKEZ = 4.5
ADIM = 0.95

IMG_H = 3.6
IMG_XMERKEZ = 3.1

# (x, düğüm sayısı, renk)
KATMANLAR = [(7.4, 4, LAC), (11.0, 4, LAC), (14.4, 2, MAVI)]
# çıktı düğümlerinin yanındaki okumalar (üstten alta)
CIKTI_ETIKET = ["mavi-siyah", "beyaz-sarı"]
# alt etiketler (çok satırlı olabilir)
GIRDI_ETIKET = "Girdi\n(görüntü, metin,\nses, vb.)"
GIZLI_ETIKET = "Gizli katmanlar"
ETIKET_FS = 12
CIKTI_FS = 12
ALT_Y = 1.15


def dugumler(x, k):
    return [(x, YMERKEZ + ADIM * (k - 1) / 2 - i * ADIM) for i in range(k)]


def metin_olc(fig, ax, metin, fs, bold=False):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x1, _), (x2, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    return x2 - x1


def genislik(fig, ax, cok_satir, fs, bold=False):
    return max(metin_olc(fig, ax, s, fs, bold) for s in cok_satir.split("\n"))


def kur():
    fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, G)
    ax.set_ylim(0, Y)
    ax.axis("off")

    img = mpimg.imread(str(GORSEL))
    img_w = IMG_H * img.shape[1] / img.shape[0]
    ix0 = IMG_XMERKEZ - img_w / 2
    ix1 = IMG_XMERKEZ + img_w / 2
    iy0 = YMERKEZ - IMG_H / 2
    iy1 = YMERKEZ + IMG_H / 2

    konum = [dugumler(x, k) for x, k, _ in KATMANLAR]

    # görsel (girdi) ile ilk gizli katman arasındaki bağlantılar
    kaynak = [(ix1, YMERKEZ + 0.9), (ix1, YMERKEZ), (ix1, YMERKEZ - 0.9)]
    for (xa, ya) in kaynak:
        for (xb, yb) in konum[0]:
            ax.plot([xa, xb], [ya, yb], color=BAG, lw=0.8, zorder=1)

    # gizli katmanlar arası ve çıktıya bağlantılar
    for a, b in zip(konum, konum[1:]):
        for (xa, ya) in a:
            for (xb, yb) in b:
                ax.plot([xa, xb], [ya, yb], color=BAG, lw=0.8, zorder=1)

    # görsel
    ax.imshow(img, extent=[ix0, ix1, iy0, iy1], aspect="auto", zorder=3)
    ax.add_patch(Rectangle((ix0, iy0), img_w, IMG_H, fill=False,
                           edgecolor=BAG, linewidth=1.2, zorder=4))

    # düğümler
    for (x, k, renk), dug in zip(KATMANLAR, konum):
        for (dx, dy) in dug:
            ax.add_patch(Circle((dx, dy), R, facecolor=renk, edgecolor="white",
                                 linewidth=1.2, zorder=3))

    # alt etiketler
    ax.text(IMG_XMERKEZ, ALT_Y, GIRDI_ETIKET, ha="center", va="center",
            fontsize=ETIKET_FS, color=GRI, linespacing=1.35)
    ax.text((KATMANLAR[0][0] + KATMANLAR[1][0]) / 2, ALT_Y, GIZLI_ETIKET,
            ha="center", va="center", fontsize=ETIKET_FS, color=GRI)

    # çıktı düğümlerinin yanındaki okumalar
    for (dx, dy), ad in zip(konum[-1], CIKTI_ETIKET):
        ax.text(dx + 0.75, dy, ad, ha="left", va="center",
                fontsize=CIKTI_FS, color=LAC, fontweight="bold", zorder=5)

    return fig, ax, konum, ix0, ix1


def kontrol(fig, ax, konum, ix0, ix1):
    sorun = 0
    if ix0 < 0.2 or ix1 > KATMANLAR[0][0] - 0.8:
        print(f"GÖRSEL TAŞIYOR: [{ix0:.2f},{ix1:.2f}]")
        sorun += 1
    # alt etiketler: taşma ve çakışma
    altlar = [(IMG_XMERKEZ, GIRDI_ETIKET),
              ((KATMANLAR[0][0] + KATMANLAR[1][0]) / 2, GIZLI_ETIKET)]
    aralik = []
    for x, ad in altlar:
        g = genislik(fig, ax, ad, ETIKET_FS)
        sol, sag = x - g / 2, x + g / 2
        if sol < 0.2 or sag > G - 0.2:
            print(f"ALT ETİKET TAŞIYOR: {ad!r} [{sol:.2f},{sag:.2f}]")
            sorun += 1
        aralik.append((sol, sag, ad))
    aralik.sort()
    for (_, s1, a1), (l2, _, a2) in zip(aralik, aralik[1:]):
        if l2 < s1 + 0.2:
            print(f"ÇAKIŞIYOR: {a1!r} ile {a2!r}")
            sorun += 1
    # çıktı okumaları sağ kenarı aşıyor mu
    for ad in CIKTI_ETIKET:
        g = metin_olc(fig, ax, ad, CIKTI_FS, True)
        if konum[-1][0][0] + 0.75 + g > G - 0.2:
            print(f"ÇIKTI ETİKETİ TAŞIYOR: {ad!r}")
            sorun += 1
    print("kontrol: " + ("SORUN VAR" if sorun else "temiz"))
    return sorun


fig, ax, konum, ix0, ix1 = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax, konum, ix0, ix1) else 0)

cikti = HEDEF / "diagram-yz-sinir-agi.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
