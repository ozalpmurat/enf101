# 13. hafta: doğrulamanın dört adımı (12 cm basım genişliğine göre çizim).
# Kullanım: python3 diyagram_betikleri/diagram-dogrulama.py [--kontrol]
# Çıktı: hafta-13-uretici-yapay-zeka/gorseller/diagram-dogrulama.png

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-13-uretici-yapay-zeka" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"
G, Y = 12.2, 4.3
KUTU_W, KUTU_H = 2.75, 2.05
BOSLUK = 0.30
SOL_X = 0.15
KUTU_Y = 0.30
OK_Y = KUTU_Y + KUTU_H / 2

ADIMLAR = [
    ("Kaynak\niste", "verdiği kaynak da\nuydurma olabilir"),
    ("Bağımsız\nkaynakla\nkarşılaştır", "kitap, kurum sitesi,\nveri tabanı"),
    ("Sayı ve\ntarihleri\nkontrol et", "rakam, tarih, isim"),
    ("Kendi\ncümlelerinle\nyeniden yaz", "hem öğrenir hem\nsahiplenir"),
]
BASLIK_FS, ALT_FS = 8.0, 7.2


def olc(fig, ax, metin, fs, bold=False):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x0, _), (x1, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    return x1 - x0


fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, G)
ax.set_ylim(0, Y)
ax.axis("off")
ax.add_patch(FancyBboxPatch((0.10, 0.08), G - 0.20, Y - 0.16,
             boxstyle="round,pad=0.02,rounding_size=0.10",
             linewidth=0, facecolor=ZEMIN, zorder=0))

for i, (baslik, alt) in enumerate(ADIMLAR):
    x = SOL_X + i * (KUTU_W + BOSLUK)
    ax.add_patch(FancyBboxPatch((x, KUTU_Y), KUTU_W, KUTU_H,
                 boxstyle="round,pad=0.02,rounding_size=0.09",
                 linewidth=1.4, edgecolor=LAC, facecolor="white", zorder=2))
    ax.add_patch(Circle((x + KUTU_W / 2, KUTU_Y + KUTU_H + 0.30), 0.24,
                 facecolor=MAVI, edgecolor="none", zorder=3))
    ax.text(x + KUTU_W / 2, KUTU_Y + KUTU_H + 0.30, str(i + 1),
            ha="center", va="center", fontsize=8.4, color="white",
            fontweight="bold", zorder=4)
    ax.text(x + KUTU_W / 2, KUTU_Y + KUTU_H - 0.72, baslik, ha="center",
            va="center", fontsize=BASLIK_FS, color=LAC, fontweight="bold",
            linespacing=1.35, zorder=3)
    ax.text(x + KUTU_W / 2, KUTU_Y + 0.45, alt, ha="center", va="center",
            fontsize=ALT_FS, color=GRI, linespacing=1.35, zorder=3)
    if i < len(ADIMLAR) - 1:
        ax.add_patch(FancyArrowPatch((x + KUTU_W + 0.05, OK_Y),
                     (x + KUTU_W + BOSLUK - 0.05, OK_Y),
                     arrowstyle="-|>", mutation_scale=12,
                     linewidth=1.3, color=MAVI, zorder=1))

if "--kontrol" in sys.argv:
    sorun = 0
    for baslik, alt in ADIMLAR:
        for s, fs, b in ((baslik, BASLIK_FS, True), (alt, ALT_FS, False)):
            for satir in s.split("\n"):
                if olc(fig, ax, satir, fs, b) > KUTU_W - 0.28:
                    print("TAŞIYOR:", satir)
                    sorun += 1
    print(f"şema: {len(ADIMLAR)} kutu, {G} cm")
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-dogrulama.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
