# 11. hafta: kişisel veri — tek tek zararsız görünen bilgiler birleşince kişiyi tanımlar.
# Sol: beş veri parçası (ad, doğum tarihi, konum, IP, fotoğraf/ses).
# Sağ: bu parçalar birleşince ortaya çıkan "tanımlanabilir kişi".
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-kisisel-veri.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-kisisel-veri.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-11-kisisel-veriler-etik/gorseller/diagram-kisisel-veri.png
#
# Şemanın içine genel başlık yazılmaz (AGENTS.md §8). "Tek başına" ve
# "birleşince" ifadeleri bölge etiketidir, şekil başlığı değildir.

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-11-kisisel-veriler-etik" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ACIK = "#DCE7F5"
ZEMIN = "#EDF2F9"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 18.0, 6.6

PARCALAR = ["Ad, soyad", "Doğum tarihi", "Konum bilgisi", "IP adresi", "Fotoğraf, ses"]

CHIP_X, CHIP_W, CHIP_H, CHIP_ARA = 0.5, 5.6, 0.8, 0.22
CHIP_Y0 = 0.85

KART_X, KART_W, KART_Y, KART_H = 10.9, 6.6, 0.9, 4.9
KART_MERKEZ = KART_X + KART_W / 2

BOLGE_FS, CHIP_FS, OK_FS, SONUC_FS, ALT_FS = 11, 10.5, 11, 12.5, 9.5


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

    # sol bölge: veri parçaları
    ax.text(CHIP_X + CHIP_W / 2, Y - 0.5, "Tek başına", ha="center", va="center",
            fontsize=BOLGE_FS, color=MAVI, fontweight="bold", zorder=3)
    for i, p in enumerate(PARCALAR):
        y = CHIP_Y0 + (len(PARCALAR) - 1 - i) * (CHIP_H + CHIP_ARA)
        ax.add_patch(FancyBboxPatch((CHIP_X, y), CHIP_W, CHIP_H,
                     boxstyle="round,pad=0.02,rounding_size=0.12",
                     linewidth=1.4, edgecolor=MAVI, facecolor=ZEMIN, zorder=2))
        ax.text(CHIP_X + CHIP_W / 2, y + CHIP_H / 2, p, ha="center", va="center",
                fontsize=CHIP_FS, color=LAC, zorder=3)

    # orta ok
    ax.add_patch(FancyArrowPatch((CHIP_X + CHIP_W + 0.25, Y / 2),
                                 (KART_X - 0.3, Y / 2),
                                 arrowstyle="-|>", mutation_scale=20,
                                 linewidth=2.2, color=MAVI, zorder=3))
    ax.text((CHIP_X + CHIP_W + KART_X) / 2, Y / 2 + 0.6, "birleşince",
            ha="center", va="center", fontsize=OK_FS, color=MAVI,
            fontweight="bold", zorder=3)

    # sağ bölge: tanımlanabilir kişi
    ax.add_patch(FancyBboxPatch((KART_X, KART_Y), KART_W, KART_H,
                 boxstyle="round,pad=0.02,rounding_size=0.18",
                 linewidth=1.8, edgecolor=LAC, facecolor=ACIK, zorder=2))
    # kişi simgesi: baş + omuzlar
    ax.add_patch(Circle((KART_MERKEZ, KART_Y + KART_H - 1.25), 0.62,
                        linewidth=1.8, edgecolor=LAC, facecolor="white", zorder=3))
    ax.add_patch(FancyBboxPatch((KART_MERKEZ - 1.0, KART_Y + KART_H - 3.15), 2.0, 1.15,
                 boxstyle="round,pad=0.02,rounding_size=0.4",
                 linewidth=1.8, edgecolor=LAC, facecolor="white", zorder=3))
    ax.text(KART_MERKEZ, KART_Y + 1.35, "sizi tanımlar", ha="center", va="center",
            fontsize=SONUC_FS, color=LAC, fontweight="bold", zorder=3)
    ax.text(KART_MERKEZ, KART_Y + 0.72, "kimliği belirlenebilir kişi",
            ha="center", va="center", fontsize=ALT_FS, color=GRI, zorder=3)
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    chip_sinir = CHIP_W - 0.6
    kart_sinir = KART_W - 0.6
    for p in PARCALAR:
        g = metin_olc(fig, ax, p, CHIP_FS, False)
        if g > chip_sinir:
            print(f"TAŞIYOR  parça: {g:.2f} > {chip_sinir:.2f}  ({p})")
            sorun += 1
    for metin, fs, bold, sinir in (("Tek başına", BOLGE_FS, True, chip_sinir),
                                   ("birleşince", OK_FS, True, 3.0),
                                   ("sizi tanımlar", SONUC_FS, True, kart_sinir),
                                   ("kimliği belirlenebilir kişi", ALT_FS, False, kart_sinir)):
        g = metin_olc(fig, ax, metin, fs, bold)
        if g > sinir:
            print(f"TAŞIYOR: {g:.2f} > {sinir:.2f}  ({metin})")
            sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-kisisel-veri.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
