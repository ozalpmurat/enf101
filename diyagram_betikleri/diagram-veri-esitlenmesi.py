# 14. hafta: telefonda çekilen fotoğrafın bulut hesabı üzerinden dizüstünde de görünmesi.
# Senkronizasyon örneği; bulut hesabındaki kopya ayrı bir yedek değildir.
# Kullanım: python3 diyagram_betikleri/diagram-veri-esitlenmesi.py [--kontrol]
# Çıktı: hafta-14-mobil-giyilebilir/gorseller/diagram-veri-esitlenmesi.png

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Polygon

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-14-mobil-giyilebilir" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
GRI = "#595959"
EKRAN = "#F4F8FD"
FOTO_ZEMIN = "#DCEBF8"
GUNES = "#E39A3B"
DAG = "#6D9BC3"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 12.6, 2.9

# Bulut: üst üste binen elipslerin birleşimi.
BULUT = [
    (6.30, 1.48, 3.30, 1.30),
    (5.20, 1.55, 1.45, 1.25),
    (5.82, 1.94, 1.55, 1.40),
    (6.78, 1.88, 1.75, 1.50),
    (7.42, 1.50, 1.50, 1.28),
]

BASLIK_FS, ALT_FS, CIHAZ_FS = 8.0, 7.2, 8.2


def olc(fig, ax, metin, fs, bold=False):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x0, _), (x1, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y0)])
    t.remove()
    return x1 - x0


def foto_ikon(ax, cx, cy, w, h):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                 boxstyle="round,pad=0.0,rounding_size=0.04",
                 linewidth=0.7, edgecolor=MAVI, facecolor=FOTO_ZEMIN,
                 zorder=5))
    ax.add_patch(Circle((cx + w * 0.22, cy + h * 0.20), min(w, h) * 0.10,
                 facecolor=GUNES, edgecolor="none", zorder=6))
    x0, x1 = cx - w / 2 + 0.04, cx + w / 2 - 0.04
    y0 = cy - h / 2 + 0.04
    ax.add_patch(Polygon([
        (x0, y0),
        (x0 + (x1 - x0) * 0.30, y0 + h * 0.48),
        (x0 + (x1 - x0) * 0.48, y0 + h * 0.22),
        (x0 + (x1 - x0) * 0.68, y0 + h * 0.44),
        (x1, y0),
    ], closed=True, facecolor=DAG, edgecolor="none", zorder=6))


fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, G)
ax.set_ylim(0, Y)
ax.axis("off")
ax.add_patch(FancyBboxPatch((0.06, 0.06), G - 0.12, Y - 0.12,
             boxstyle="round,pad=0.02,rounding_size=0.10",
             linewidth=0, facecolor=ZEMIN, zorder=0))

# Telefon (sol)
px, py, pw, ph = 1.55, 0.58, 1.30, 1.96
ax.add_patch(FancyBboxPatch((px, py), pw, ph,
             boxstyle="round,pad=0.02,rounding_size=0.16",
             linewidth=1.5, edgecolor=LAC, facecolor="white", zorder=2))
ax.add_patch(FancyBboxPatch((px + 0.09, py + 0.20), pw - 0.18, ph - 0.42,
             boxstyle="round,pad=0.0,rounding_size=0.04",
             linewidth=0.7, edgecolor="#C3D2E7", facecolor=EKRAN, zorder=3))
ax.add_patch(FancyBboxPatch((px + pw / 2 - 0.18, py + ph - 0.13), 0.36, 0.045,
             boxstyle="round,pad=0.0,rounding_size=0.02",
             linewidth=0, facecolor=LAC, zorder=4))
ax.add_patch(FancyBboxPatch((px + pw / 2 - 0.18, py + 0.07), 0.36, 0.045,
             boxstyle="round,pad=0.0,rounding_size=0.02",
             linewidth=0, facecolor=LAC, zorder=4))
foto_ikon(ax, px + pw / 2, py + ph * 0.60, 0.76, 0.58)
ax.text(px + pw / 2, 0.30, "Telefon", ha="center", va="center",
        fontsize=CIHAZ_FS, color=LAC, fontweight="bold", zorder=5)

# Bulut hesabı (orta)
for cx, cy, w, h in BULUT:
    ax.add_patch(Ellipse((cx, cy), w + 0.12, h + 0.12,
                 facecolor=LAC, edgecolor="none", zorder=2))
for cx, cy, w, h in BULUT:
    ax.add_patch(Ellipse((cx, cy), w, h,
                 facecolor="white", edgecolor="none", zorder=3))
ax.text(6.30, 1.74, "BULUT HESABI", ha="center", va="center",
        fontsize=BASLIK_FS, color=MAVI, fontweight="bold", zorder=5)
ax.text(6.30, 1.35, "(eşitlenen kopya)", ha="center", va="center",
        fontsize=ALT_FS, color=GRI, zorder=5)

# Dizüstü (sağ)
lx, ly, lw, lh = 9.55, 0.88, 2.20, 1.36
ax.add_patch(FancyBboxPatch((lx, ly), lw, lh,
             boxstyle="round,pad=0.02,rounding_size=0.08",
             linewidth=1.5, edgecolor=LAC, facecolor="white", zorder=2))
ax.add_patch(FancyBboxPatch((lx + 0.10, ly + 0.10), lw - 0.20, lh - 0.20,
             boxstyle="round,pad=0.0,rounding_size=0.03",
             linewidth=0.7, edgecolor="#C3D2E7", facecolor=EKRAN, zorder=3))
foto_ikon(ax, lx + lw / 2, ly + lh * 0.50, 1.10, 0.80)
ax.add_patch(FancyBboxPatch((lx - 0.16, ly - 0.16), lw + 0.32, 0.16,
             boxstyle="round,pad=0.0,rounding_size=0.04",
             linewidth=1.5, edgecolor=LAC, facecolor="white", zorder=4))
ax.text(lx + lw / 2, 0.30, "Dizüstü", ha="center", va="center",
        fontsize=CIHAZ_FS, color=LAC, fontweight="bold", zorder=5)

# Çift yönlü eşitleme okları (uçlar cihaz/bulut kenarına boşluksuz oturur)
ax.add_patch(FancyArrowPatch((2.90, 1.56), (4.40, 1.56),
             arrowstyle="<|-|>", mutation_scale=10, linewidth=1.2,
             color=MAVI, shrinkA=0, shrinkB=0, zorder=1))
ax.add_patch(FancyArrowPatch((8.24, 1.56), (9.51, 1.56),
             arrowstyle="<|-|>", mutation_scale=10, linewidth=1.2,
             color=MAVI, shrinkA=0, shrinkB=0, zorder=1))

if "--kontrol" in sys.argv:
    sorun = 0
    for metin, genislik, fs, kalin in [
        ("Telefon", 2.4, CIHAZ_FS, True),
        ("Dizüstü", 2.4, CIHAZ_FS, True),
        ("BULUT HESABI", 3.0, BASLIK_FS, True),
        ("(eşitlenen kopya)", 3.0, ALT_FS, False),
    ]:
        if olc(fig, ax, metin, fs, kalin) > genislik - 0.10:
            print("TAŞIYOR:", metin)
            sorun += 1
    print(f"şema: telefon ↔ bulut hesabı ↔ dizüstü, {G} × {Y} cm")
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-veri-esitlenmesi.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
