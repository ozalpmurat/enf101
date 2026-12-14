# 14. hafta: uygulama izinlerinde sorulacak üç soru (12,6 cm basım genişliğine göre çizim).
# Kullanım: python3 diyagram_betikleri/diagram-izinler.py [--kontrol]
# Çıktı: hafta-14-mobil-giyilebilir/gorseller/diagram-izinler.png

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-14-mobil-giyilebilir" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 12.6, 3.5
KART_W = 3.86
BOSLUK = 0.36
SOL_X = 0.14
KART_Y, KART_H = 0.20, 3.10

SORULAR = [
    ("GEREKLİ Mİ?", "Bu izin olmadan\nuygulama işini\nyapabilir mi?"),
    ("ORANTILI MI?", "İzin, uygulamanın\nişleviyle uyumlu mu?"),
    ("NE ZAMAN?", "\"Yalnızca kullanırken\"\nseçeneği var mı;\nsürekli mi açık?"),
]
BASLIK_FS, ALT_FS = 8.4, 7.4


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
ax.add_patch(FancyBboxPatch((0.08, 0.07), G - 0.16, Y - 0.14,
             boxstyle="round,pad=0.02,rounding_size=0.10",
             linewidth=0, facecolor=ZEMIN, zorder=0))

for i, (baslik, alt) in enumerate(SORULAR):
    x = SOL_X + i * (KART_W + BOSLUK)
    ax.add_patch(FancyBboxPatch((x, KART_Y), KART_W, KART_H,
                 boxstyle="round,pad=0.02,rounding_size=0.09",
                 linewidth=1.4, edgecolor=LAC, facecolor="white", zorder=2))
    ax.add_patch(Circle((x + KART_W / 2, KART_Y + KART_H - 0.30), 0.22,
                 facecolor=MAVI, edgecolor="white", linewidth=1.2, zorder=3))
    ax.text(x + KART_W / 2, KART_Y + KART_H - 0.30, str(i + 1),
            ha="center", va="center", fontsize=8.4, color="white",
            fontweight="bold", zorder=4)
    ax.text(x + KART_W / 2, KART_Y + KART_H - 0.80, baslik, ha="center",
            va="center", fontsize=BASLIK_FS, color=LAC, fontweight="bold",
            zorder=3)
    ax.text(x + KART_W / 2, KART_Y + 1.00, alt, ha="center", va="center",
            fontsize=ALT_FS, color=GRI, linespacing=1.45, zorder=3)

if "--kontrol" in sys.argv:
    sorun = 0
    ic = KART_W - 0.30
    for baslik, alt in SORULAR:
        for s, fs, b in ((baslik, BASLIK_FS, True), (alt, ALT_FS, False)):
            for satir in s.split("\n"):
                if olc(fig, ax, satir, fs, b) > ic:
                    print("TAŞIYOR:", satir)
                    sorun += 1
    print(f"şema: {len(SORULAR)} kutu, {G} × {Y} cm")
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-izinler.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
