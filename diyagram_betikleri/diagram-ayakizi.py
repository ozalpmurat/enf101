# 11. hafta: dijital ayak izi — aktif ve pasif izin birleşmesi.
# İki kutu (AKTİF İZ + PASİF İZ) "+" ile birleşip SONUÇ kutusuna akar.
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
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-11-kisisel-veriler-etik" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
ACIK = "#DCE7F5"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 18.0, 6.2

KUTU_W, KUTU_H, KUTU_Y = 5.4, 2.1, 3.6
SOL_X, SAG_X = 1.2, G - 1.2 - KUTU_W
ARTI_X, ARTI_Y = G / 2, KUTU_Y + KUTU_H / 2

SONUC_W, SONUC_H, SONUC_Y = 10.8, 2.35, 0.45
SONUC_X = (G - SONUC_W) / 2

BASLIK_FS, GOVDE_FS, ALT_FS, ARTI_FS, SONUC_FS = 12.5, 9.5, 9.5, 22, 12.5
IC_PAY = 0.35

YANLAR = [
    (SOL_X, "AKTİF İZ", "bilerek paylaştıklarınız", "(paylaşım, yorum, üyelik)"),
    (SAG_X, "PASİF İZ", "kendiliğinden toplananlar", "(konum, çerez, tarama)"),
]
SONUC = ("SONUÇ", "kalıcı · aranabilir · birleştirilebilir")


def metin_olc(fig, ax, metin, fs, bold):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x1, _), (x2, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    return x2 - x1


def kutu(ax, x, y, w, h, kenar, zemin):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                 boxstyle="round,pad=0.02,rounding_size=0.16",
                 linewidth=1.6, edgecolor=kenar, facecolor=zemin, zorder=2))


def kur():
    fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, G)
    ax.set_ylim(0, Y)
    ax.axis("off")

    for x, baslik, ust, alt in YANLAR:
        kutu(ax, x, KUTU_Y, KUTU_W, KUTU_H, LAC, ZEMIN)
        cy = KUTU_Y + KUTU_H / 2
        ax.text(x + KUTU_W / 2, cy + 0.55, baslik, ha="center", va="center",
                fontsize=BASLIK_FS, color=LAC, fontweight="bold", zorder=3)
        ax.text(x + KUTU_W / 2, cy - 0.1, ust, ha="center", va="center",
                fontsize=GOVDE_FS, color=LAC, zorder=3)
        ax.text(x + KUTU_W / 2, cy - 0.7, alt, ha="center", va="center",
                fontsize=ALT_FS, color=GRI, zorder=3)

    # birleşme işareti
    ax.text(ARTI_X, ARTI_Y, "+", ha="center", va="center",
            fontsize=ARTI_FS, color=MAVI, fontweight="bold", zorder=3)

    # sonuç kutusuna inen iki ok
    ax.add_patch(FancyArrowPatch((SOL_X + KUTU_W / 2, KUTU_Y),
                                 (SONUC_X + SONUC_W * 0.32, SONUC_Y + SONUC_H),
                                 arrowstyle="-|>", mutation_scale=17,
                                 linewidth=2.0, color=MAVI, zorder=3))
    ax.add_patch(FancyArrowPatch((SAG_X + KUTU_W / 2, KUTU_Y),
                                 (SONUC_X + SONUC_W * 0.68, SONUC_Y + SONUC_H),
                                 arrowstyle="-|>", mutation_scale=17,
                                 linewidth=2.0, color=MAVI, zorder=3))

    # sonuç kutusu
    kutu(ax, SONUC_X, SONUC_Y, SONUC_W, SONUC_H, MAVI, ACIK)
    cy = SONUC_Y + SONUC_H / 2
    ax.text(G / 2, cy + 0.38, SONUC[0], ha="center", va="center",
            fontsize=SONUC_FS, color=MAVI, fontweight="bold", zorder=3)
    ax.text(G / 2, cy - 0.42, SONUC[1], ha="center", va="center",
            fontsize=GOVDE_FS + 1, color=GRI, zorder=3)
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    sinir = KUTU_W - 2 * IC_PAY
    for _, baslik, ust, alt in YANLAR:
        for metin, fs, bold in ((baslik, BASLIK_FS, True),
                                (ust, GOVDE_FS, False), (alt, ALT_FS, False)):
            g = metin_olc(fig, ax, metin, fs, bold)
            if g > sinir:
                print(f"TAŞIYOR  yan kutu: {g:.2f} > {sinir:.2f}  ({metin})")
                sorun += 1
    sonuc_sinir = SONUC_W - 2 * IC_PAY
    for metin, fs, bold in ((SONUC[0], SONUC_FS, True),
                            (SONUC[1], GOVDE_FS + 1, False)):
        g = metin_olc(fig, ax, metin, fs, bold)
        if g > sonuc_sinir:
            print(f"TAŞIYOR  sonuç: {g:.2f} > {sonuc_sinir:.2f}  ({metin})")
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
