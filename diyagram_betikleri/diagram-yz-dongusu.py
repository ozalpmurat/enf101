# 12. hafta: büyük veri ile yapay zekâ arasındaki döngü.
# İki kutu (BÜYÜK VERİ, YAPAY ZEKÂ) ve aralarında kesişmeyen iki yay.
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-yz-dongusu.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-yz-dongusu.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-12-yapay-zeka-okuryazarligi/gorseller/diagram-yz-dongusu.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8). Bu şema, tek yönlü
# "veri → model → eğitim" akışından (diagram-yz-akis) farklıdır: burada iki
# taraf birbirini besleyen bir halka oluşturur. Üst yay soldan sağa, alt yay
# sağdan sola akar; ikisi de kutuların dışına doğru kavislenir, böylece
# ortada kesişmezler ve etiketler yayın üstüne binmez.

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-12-yapay-zeka-okuryazarligi" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
ACIK = "#DCE7F5"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 16.0, 6.4

KUTU_W, KUTU_H, KUTU_Y = 4.8, 1.9, 2.25
SOL_X = 0.6
SAG_X = G - 0.6 - KUTU_W
MERKEZ_Y = KUTU_Y + KUTU_H / 2

BASLIK_FS, ALT_FS, ETIKET_FS = 13, 9.5, 9.5
IC_PAY = 0.35

# Yayın uç noktaları ve kavis miktarı.
KAVIS = 0.45
UC_KAYMA = 0.40   # uçların merkez çizgisinden dikey kayması

KUTULAR = [
    (SOL_X, "BÜYÜK VERİ", "çok, hızlı, çeşitli"),
    (SAG_X, "YAPAY ZEKÂ", "öğrenir ve üretir"),
]

UST_ETIKET = "eğitim için kullanılır"
ALT_ETIKET = "kullanım yeni veri üretir"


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

    for i, (x, baslik, alt) in enumerate(KUTULAR):
        kenar, zemin = (LAC, ZEMIN) if i == 0 else (MAVI, ACIK)
        ax.add_patch(FancyBboxPatch((x, KUTU_Y), KUTU_W, KUTU_H,
                     boxstyle="round,pad=0.02,rounding_size=0.18",
                     linewidth=1.8, edgecolor=kenar, facecolor=zemin, zorder=2))
        cx = x + KUTU_W / 2
        ax.text(cx, MERKEZ_Y + 0.3, baslik, ha="center", va="center",
                fontsize=BASLIK_FS, color=kenar, fontweight="bold", zorder=3)
        ax.text(cx, MERKEZ_Y - 0.45, alt, ha="center", va="center",
                fontsize=ALT_FS, color=GRI, zorder=3)

    # Üst yay: büyük veri → yapay zekâ (kutuların üstüne doğru kavislenir).
    ax.add_patch(FancyArrowPatch((SOL_X + KUTU_W, MERKEZ_Y + UC_KAYMA),
                                 (SAG_X, MERKEZ_Y + UC_KAYMA),
                                 connectionstyle=f"arc3,rad={-KAVIS}",
                                 arrowstyle="-|>", mutation_scale=18,
                                 linewidth=2.2, color=MAVI, zorder=3))
    ax.text(G / 2, MERKEZ_Y + 2.0, UST_ETIKET, ha="center", va="center",
            fontsize=ETIKET_FS, color=GRI, fontweight="bold", zorder=3)

    # Alt yay: yapay zekâ → büyük veri (kutuların altına doğru kavislenir).
    ax.add_patch(FancyArrowPatch((SAG_X, MERKEZ_Y - UC_KAYMA),
                                 (SOL_X + KUTU_W, MERKEZ_Y - UC_KAYMA),
                                 connectionstyle=f"arc3,rad={-KAVIS}",
                                 arrowstyle="-|>", mutation_scale=18,
                                 linewidth=2.2, color=MAVI, zorder=3))
    ax.text(G / 2, MERKEZ_Y - 2.0, ALT_ETIKET, ha="center", va="center",
            fontsize=ETIKET_FS, color=GRI, fontweight="bold", zorder=3)
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    sinir = KUTU_W - 2 * IC_PAY
    for _, baslik, alt in KUTULAR:
        for metin, fs, bold in ((baslik, BASLIK_FS, True), (alt, ALT_FS, False)):
            g = metin_olc(fig, ax, metin, fs, bold)
            if g > sinir:
                print(f"TAŞIYOR  kutu: {g:.2f} > {sinir:.2f}  ({metin})")
                sorun += 1
    for etiket in (UST_ETIKET, ALT_ETIKET):
        g = metin_olc(fig, ax, etiket, ETIKET_FS, True)
        if g > SAG_X - (SOL_X + KUTU_W):
            print(f"TAŞIYOR  etiket: {g:.2f} > {SAG_X - (SOL_X + KUTU_W):.2f}  ({etiket})")
            sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-yz-dongusu.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
