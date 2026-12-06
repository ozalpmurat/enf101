# 12. hafta: yanılgı (halüsinasyon) — kendinden emin ama yanlış cevap.
# İki satırlı akış: (üst) SORU → kendinden emin cevap; (alt) bağımsız doğrulama.
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-halusinasyon.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-halusinasyon.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-12-yapay-zeka-okuryazarligi/gorseller/diagram-halusinasyon.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8). Sade mesaj şudur: bir soru
# sorulur → model kendinden emin bir cevap verir ama bu cevap yanlış olabilir →
# doğru yol, bilgiyi bağımsız bir kaynaktan doğrulamaktır. Renkler kutunun
# niteliğini taşır (kırmızı: şüphe, yeşil: güvenli yol); simge kullanılmaz
# (AGENTS.md §9).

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
GRI = "#595959"
KIRMIZI_K = "#9E2B2B"
KIRMIZI_Z = "#F3DEDE"
YESIL_K = "#2E6B3E"
YESIL_Z = "#E3F2E6"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 16.0, 7.0

KUTU_H = 2.2
UST_Y = 4.3          # üst satırın alt kenarı
ALT_Y = 0.9          # alt satırın alt kenarı
KUCUK_W, BUYUK_W = 3.4, 8.2
KUCUK_X = 0.7
BUYUK_X = 5.5
ARA = 1.4            # SORU ile cevap kutusu arasındaki boşluk
IC_PAY = 0.35

BASLIK_FS, ALT_FS, ETIKET_FS = 12.5, 9.5, 9.5

SORU = ("SORU", None, LAC, ZEMIN)
CEVAP = ("KENDİNDEN EMİN CEVAP", "yanlış ya da uydurma olabilir", KIRMIZI_K, KIRMIZI_Z)
DOGRULAMA = ("BAĞIMSIZ DOĞRULAMA", "güvenilir kaynakla karşılaştır", YESIL_K, YESIL_Z)

DOGRU_YOL = "doğru yol"


def metin_olc(fig, ax, metin, fs, bold):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x1, _), (x2, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    return x2 - x1


def kutu(ax, x, y, w, baslik, alt, kenar, zemin):
    ax.add_patch(FancyBboxPatch((x, y), w, KUTU_H,
                 boxstyle="round,pad=0.02,rounding_size=0.16",
                 linewidth=1.8, edgecolor=kenar, facecolor=zemin, zorder=2))
    cx = x + w / 2
    cy = y + KUTU_H / 2
    dy = 0.32 if alt else 0.0
    ax.text(cx, cy + dy, baslik, ha="center", va="center",
            fontsize=BASLIK_FS, color=kenar, fontweight="bold", zorder=3)
    if alt:
        ax.text(cx, cy - 0.45, alt, ha="center", va="center",
                fontsize=ALT_FS, color=GRI, zorder=3)


def kur():
    fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, G)
    ax.set_ylim(0, Y)
    ax.axis("off")

    # Üst satır: SORU → kendinden emin cevap
    kutu(ax, KUCUK_X, UST_Y, KUCUK_W, *SORU)
    kutu(ax, BUYUK_X, UST_Y, BUYUK_W, *CEVAP)
    y_ust = UST_Y + KUTU_H / 2
    ax.add_patch(FancyArrowPatch((KUCUK_X + KUCUK_W + 0.1, y_ust),
                                 (BUYUK_X - 0.1, y_ust),
                                 arrowstyle="-|>", mutation_scale=18,
                                 linewidth=2.2, color=MAVI, zorder=3))

    # Alt satır: bağımsız doğrulama (cevabın altında, doğru yol)
    kutu(ax, BUYUK_X, ALT_Y, BUYUK_W, *DOGRULAMA)
    x_orta = BUYUK_X + BUYUK_W / 2
    ax.add_patch(FancyArrowPatch((x_orta, UST_Y),
                                 (x_orta, ALT_Y + KUTU_H),
                                 arrowstyle="-|>", mutation_scale=18,
                                 linewidth=2.2, color=MAVI, zorder=3))
    ax.text(x_orta + 0.25, (UST_Y + ALT_Y + KUTU_H) / 2, DOGRU_YOL,
            ha="left", va="center",
            fontsize=ETIKET_FS, color=GRI, fontweight="bold", zorder=3)
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    for w, (baslik, alt, _, _) in ((KUCUK_W, SORU), (BUYUK_W, CEVAP), (BUYUK_W, DOGRULAMA)):
        for metin, fs, bold in ((baslik, BASLIK_FS, True), (alt, ALT_FS, False)):
            if not metin:
                continue
            g = metin_olc(fig, ax, metin, fs, bold)
            if g > w - 2 * IC_PAY:
                print(f"TAŞIYOR: {g:.2f} > {w - 2 * IC_PAY:.2f}  ({metin})")
                sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-halusinasyon.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
