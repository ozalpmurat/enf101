# 12. hafta: çay demleme algoritması — akış diyagramı.
# Sıra (kutular), karar (baklava dilimi), tekrar (geri dönen ok).
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-algoritma.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-algoritma.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-12-yapay-zeka-okuryazarligi/gorseller/diagram-algoritma.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8): başlık ders notunda şekil
# altyazısı, sunuda slayt başlığıdır. Kutular işleri, baklava dilimi kararı,
# oklar izlenecek sırayı gösterir. "Bekle" adımı karara geri döner: bu ok
# algoritmanın "tekrar" öğesini görünür kılar.

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon
from matplotlib.path import Path as MPath

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-12-yapay-zeka-okuryazarligi" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 15.0, 9.2
CX = 5.6
KUTU_W, KUTU_H = 5.8, 1.0
ADIM_FS, KARAR_FS, ETIKET_FS = 11.5, 10.5, 10

# sıralı adımlar (üstten aşağı); y = kutunun alt kenarı
ADIMLAR = [("Suyu kaynat.", 8.05),
           ("Çaydanlığa çay koy.", 6.65),
           ("Kaynar suyu ekle.", 5.25)]

DIAM_MERKEZ = (CX, 3.55)
DIAM_HW, DIAM_HH = 3.10, 1.25        # yatay/dikey yarıçap
B5 = ("Servis et.", 0.75)            # kararın "Evet" çıkışı
B4 = ("Bekle.", 10.6, 3.05, 3.2, 1.0)  # kararın "Hayır" çıkışı (sağda)


def metin_olc(fig, ax, metin, fs, bold):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x1, _), (x2, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    return x2 - x1


def kutu(ax, x, y, w, h, metin, kenar=LAC, zemin=ZEMIN, fs=ADIM_FS, bold=True):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                 boxstyle="round,pad=0.02,rounding_size=0.14",
                 linewidth=1.6, edgecolor=kenar, facecolor=zemin, zorder=2))
    ax.text(x + w / 2, y + h / 2, metin, ha="center", va="center",
            fontsize=fs, color=kenar if bold else LAC,
            fontweight="bold" if bold else "normal", zorder=3)


def ok(ax, p1, p2, etiket=None, etiket_pos=None):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=16,
                                 linewidth=2.0, color=MAVI, zorder=3))
    if etiket:
        ax.text(*etiket_pos, etiket, ha="center", va="center",
                fontsize=ETIKET_FS, color=GRI, zorder=3)


def kur():
    fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, G)
    ax.set_ylim(0, Y)
    ax.axis("off")

    # sıralı adımlar ve aralarındaki oklar
    for metin, y in ADIMLAR:
        kutu(ax, CX - KUTU_W / 2, y, KUTU_W, KUTU_H, metin)
    for i in range(len(ADIMLAR) - 1):
        ok(ax, (CX, ADIMLAR[i][1]), (CX, ADIMLAR[i][1] - 0.4))
    ok(ax, (CX, ADIMLAR[-1][1]), (CX, DIAM_MERKEZ[1] + DIAM_HH))

    # karar (baklava dilimi)
    mx, my = DIAM_MERKEZ
    ax.add_patch(Polygon([(mx, my + DIAM_HH), (mx + DIAM_HW, my),
                          (mx, my - DIAM_HH), (mx - DIAM_HW, my)],
                 closed=True, linewidth=1.8, edgecolor=MAVI,
                 facecolor=ZEMIN, zorder=2))
    ax.text(mx, my + 0.28, "Yeterince", ha="center", va="center",
            fontsize=KARAR_FS, color=MAVI, fontweight="bold", zorder=3)
    ax.text(mx, my - 0.28, "demlendi mi?", ha="center", va="center",
            fontsize=KARAR_FS, color=MAVI, fontweight="bold", zorder=3)

    # "Evet" çıkışı: karardan aşağı, servis et
    ok(ax, (mx, my - DIAM_HH), (mx, B5[1] + KUTU_H), "Evet", (mx + 0.55, my - DIAM_HH - 0.35))
    kutu(ax, CX - KUTU_W / 2, B5[1], KUTU_W, KUTU_H, B5[0])

    # "Hayır" çıkışı: karardan sağa, bekle
    _, bx, by, bw, bh = B4
    ok(ax, (mx + DIAM_HW, my), (bx, my), "Hayır", ((mx + DIAM_HW + bx) / 2, my + 0.35))
    kutu(ax, bx, by, bw, bh, B4[0])

    # tekrar: bekle → karara geri dönen ok (üstten dolanır)
    yol = MPath([(bx + bw / 2, by + bh), (bx + bw / 2, by + bh + 0.7),
                 (mx + 1.7, by + bh + 0.7), (mx + 1.7, my + 0.49)],
                [MPath.MOVETO, MPath.LINETO, MPath.LINETO, MPath.LINETO])
    ax.add_patch(FancyArrowPatch(path=yol, arrowstyle="-|>", mutation_scale=16,
                                 linewidth=2.0, color=MAVI, zorder=3))
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    sinir = KUTU_W - 0.7
    for metin, _ in ADIMLAR + [B5]:
        g = metin_olc(fig, ax, metin, ADIM_FS, True)
        if g > sinir:
            print(f"TAŞIYOR  adım: {g:.2f} > {sinir:.2f}  ({metin})")
            sorun += 1
    g = metin_olc(fig, ax, B4[0], ADIM_FS, True)
    if g > B4[3] - 0.7:
        print(f"TAŞIYOR  bekle: {g:.2f} > {B4[3] - 0.7:.2f}  ({B4[0]})")
        sorun += 1
    mx, my = DIAM_MERKEZ
    for metin, dy in (("Yeterince", 0.28), ("demlendi mi?", -0.28)):
        g = metin_olc(fig, ax, metin, KARAR_FS, True)
        # baklava diliminin o yükseklikteki yarı genişliği
        yari = DIAM_HW * (1 - abs(dy) / DIAM_HH)
        if g / 2 + 0.15 > yari:
            print(f"TAŞIYOR  karar: {g / 2 + 0.15:.2f} > {yari:.2f}  ({metin})")
            sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-algoritma.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
