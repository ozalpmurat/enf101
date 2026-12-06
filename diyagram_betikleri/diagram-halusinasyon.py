# 12. hafta: yanılgı (halüsinasyon) — kendinden emin ama yanlış cevap.
# Üç adım: SORU → kendinden emin cevap (uydurma olabilir) → bağımsız doğrulama.
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-halusinasyon.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-halusinasyon.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-12-yapay-zeka-okuryazarligi/gorseller/diagram-halusinasyon.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8). Ortadaki kutunun kırmızı
# çerçevesi "şüphelen" uyarısıdır; simge değil renk ve söz kullanılır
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
ACIK = "#DCE7F5"
GRI = "#595959"
KIRMIZI_K = "#9E2B2B"
KIRMIZI_Z = "#F3DEDE"
YESIL_K = "#2E6B3E"
YESIL_Z = "#E3F2E6"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 18.0, 4.6
KUTU_H, KUTU_Y = 2.5, 1.05
ARA = 1.0

BASLIK_FS, ALT_FS = 12, 9.5
IC_PAY = 0.3

# (genişlik, başlık, alt satır, kenar, zemin)
ADIMLAR = [
    (3.5, "SORU", None, LAC, ZEMIN),
    (6.1, "Kendinden emin cevap", "olmayan kaynak · uydurma sayı", KIRMIZI_K, KIRMIZI_Z),
    (5.6, "DOĞRULAMA", "bağımsız kaynakla karşılaştır", YESIL_K, YESIL_Z),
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
    x = (G - (sum(a[0] for a in ADIMLAR) + 2 * ARA)) / 2
    for i, (w, baslik, alt, kenar, zemin) in enumerate(ADIMLAR):
        ax.add_patch(FancyBboxPatch((x, KUTU_Y), w, KUTU_H,
                     boxstyle="round,pad=0.02,rounding_size=0.16",
                     linewidth=1.8, edgecolor=kenar, facecolor=zemin, zorder=2))
        cx, cy = x + w / 2, KUTU_Y + KUTU_H / 2
        ax.text(cx, cy + (0.3 if alt else 0), baslik, ha="center", va="center",
                fontsize=BASLIK_FS, color=kenar, fontweight="bold", zorder=3)
        if alt:
            ax.text(cx, cy - 0.45, alt, ha="center", va="center",
                    fontsize=ALT_FS, color=GRI, zorder=3)
        if i < len(ADIMLAR) - 1:
            ax.add_patch(FancyArrowPatch((x + w + 0.1, KUTU_Y + KUTU_H / 2),
                                         (x + w + ARA - 0.1, KUTU_Y + KUTU_H / 2),
                                         arrowstyle="-|>", mutation_scale=18,
                                         linewidth=2.2, color=MAVI, zorder=3))
        x += w + ARA
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    for w, baslik, alt, _, _ in ADIMLAR:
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
