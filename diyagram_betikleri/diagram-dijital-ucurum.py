# 14. hafta: dijital uçurumun üç katmanı (12,6 cm basım genişliğine göre).
# Kullanım: python3 diyagram_betikleri/diagram-dijital-ucurum.py [--kontrol]
# Çıktı: hafta-14-mobil-giyilebilir/gorseller/diagram-dijital-ucurum.png

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-14-mobil-giyilebilir" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 12.6, 3.4
KART_W = 3.50
BOSLUK = 0.45
SOL_X = 0.20
KART_Y, KART_H = 0.18, 2.55

KATMANLAR = [
    ("İnternet erişimi", "çevrimiçi ders,\nkamu hizmeti,\nbilgiye erişim"),
    ("Cihaz sahipliği", "bilgisayar,\ntelefon, tablet"),
    ("Dijital beceri", "kullanma,\ndeğerlendirme,\nüretme"),
]
BASLIK_FS, ALT_FS, OK_FS = 8.2, 7.2, 7.2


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
ax.add_patch(FancyBboxPatch((0.08, 0.06), G - 0.16, Y - 0.12,
             boxstyle="round,pad=0.02,rounding_size=0.10",
             linewidth=0, facecolor=ZEMIN, zorder=0))

for i, (baslik, alt) in enumerate(KATMANLAR):
    x = SOL_X + i * (KART_W + BOSLUK)
    ax.add_patch(FancyBboxPatch((x, KART_Y), KART_W, KART_H,
                 boxstyle="round,pad=0.02,rounding_size=0.09",
                 linewidth=1.4, edgecolor=LAC, facecolor="white", zorder=2))
    ax.add_patch(Circle((x + 0.38, KART_Y + KART_H - 0.38), 0.20,
                 facecolor=MAVI, edgecolor="none", zorder=3))
    ax.text(x + 0.38, KART_Y + KART_H - 0.38, str(i + 1), ha="center",
            va="center", fontsize=8.2, color="white", fontweight="bold",
            zorder=4)
    ax.text(x + 0.68, KART_Y + KART_H - 0.38, baslik, ha="left", va="center",
            fontsize=BASLIK_FS, color=LAC, fontweight="bold", zorder=3)
    ax.text(x + KART_W / 2, KART_Y + 0.70, alt, ha="center", va="center",
            fontsize=ALT_FS, color=GRI, linespacing=1.45, zorder=3)

ax.add_patch(FancyArrowPatch((0.55, 3.02), (10.20, 3.02),
             arrowstyle="-|>", mutation_scale=11, linewidth=1.2,
             color=MAVI, zorder=1))
ax.text(11.35, 3.02, "eğitim ve iş\nfırsatları", ha="center", va="center",
        fontsize=OK_FS, color=LAC, linespacing=1.3, zorder=2)

if "--kontrol" in sys.argv:
    sorun = 0
    for baslik, alt in KATMANLAR:
        if olc(fig, ax, baslik, BASLIK_FS, True) > KART_W - 0.90:
            print("TAŞIYOR:", baslik)
            sorun += 1
        for satir in alt.split("\n"):
            if olc(fig, ax, satir, ALT_FS) > KART_W - 0.30:
                print("TAŞIYOR:", satir)
                sorun += 1
    for satir in ("eğitim ve iş", "fırsatları"):
        if olc(fig, ax, satir, OK_FS) > 1.55:
            print("TAŞIYOR:", satir)
            sorun += 1
    print(f"şema: {len(KATMANLAR)} katman, {G} × {Y} cm")
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-dijital-ucurum.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
