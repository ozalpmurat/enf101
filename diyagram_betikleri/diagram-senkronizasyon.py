# 14. hafta: senkronizasyon ile yedeklemenin farkı (12,6 cm basım genişliğine göre).
# Kullanım: python3 diyagram_betikleri/diagram-senkronizasyon.py [--kontrol]
# Çıktı: hafta-14-mobil-giyilebilir/gorseller/diagram-senkronizasyon.png

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-14-mobil-giyilebilir" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 12.6, 4.5
PANEL_W = 6.10
PANEL_H = 4.22
PANEL_Y = 0.14
SOL_X, SAG_X = 0.10, 6.40

BASLIK_FS, KUTU_FS, ALT_FS = 8.6, 7.6, 7.2


def olc(fig, ax, metin, fs, bold=False):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x0, _), (x1, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    return x1 - x0


def kutu(fig, ax, x, y, w, h, metin, fs=KUTU_FS, bold=False, renk=LAC):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                 boxstyle="round,pad=0.02,rounding_size=0.07",
                 linewidth=1.2, edgecolor=renk, facecolor="white", zorder=2))
    ax.text(x + w / 2, y + h / 2, metin, ha="center", va="center",
            fontsize=fs, color=LAC if bold else GRI,
            fontweight="bold" if bold else "normal",
            linespacing=1.3, zorder=3)


fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, G)
ax.set_ylim(0, Y)
ax.axis("off")
ax.add_patch(FancyBboxPatch((0.06, 0.06), G - 0.12, Y - 0.12,
             boxstyle="round,pad=0.02,rounding_size=0.10",
             linewidth=0, facecolor=ZEMIN, zorder=0))

# Sol panel: aynı hesap, üç cihaz
ax.add_patch(FancyBboxPatch((SOL_X, PANEL_Y), PANEL_W, PANEL_H,
             boxstyle="round,pad=0.02,rounding_size=0.09",
             linewidth=1.2, edgecolor=LAC, facecolor="white", zorder=1))
ax.text(SOL_X + PANEL_W / 2, PANEL_Y + PANEL_H - 0.36, "SENKRONİZASYON",
        ha="center", va="center", fontsize=BASLIK_FS, color=LAC,
        fontweight="bold", zorder=2)

cihazlar = [("Telefon", 3.20), ("Dizüstü", 2.45), ("Tablet", 1.70)]
for ad, cy in cihazlar:
    kutu(fig, ax, SOL_X + 0.25, cy - 0.27, 1.70, 0.54, ad)
    ax.add_patch(FancyArrowPatch((SOL_X + 2.02, cy), (SOL_X + 3.38, 2.45),
                 arrowstyle="<|-|>", mutation_scale=10, linewidth=1.1,
                 color=MAVI, connectionstyle="arc3,rad=0.0", zorder=1))
kutu(fig, ax, SOL_X + 3.40, 1.72, 2.35, 1.48, "Bulut\nhesabı",
     fs=8.2, bold=True)

ax.text(SOL_X + PANEL_W / 2, 0.82, "Aynı veri her cihazda.",
        ha="center", va="center", fontsize=ALT_FS, color=GRI, zorder=2)
ax.text(SOL_X + PANEL_W / 2, 0.50, "Birinde silinen, hepsinden silinir.",
        ha="center", va="center", fontsize=ALT_FS, color=GRI, zorder=2)

# Sağ panel: ayrı kopya
ax.add_patch(FancyBboxPatch((SAG_X, PANEL_Y), PANEL_W, PANEL_H,
             boxstyle="round,pad=0.02,rounding_size=0.09",
             linewidth=1.2, edgecolor=LAC, facecolor="white", zorder=1))
ax.text(SAG_X + PANEL_W / 2, PANEL_Y + PANEL_H - 0.36, "YEDEKLEME",
        ha="center", va="center", fontsize=BASLIK_FS, color=LAC,
        fontweight="bold", zorder=2)

kutu(fig, ax, SAG_X + 0.30, 2.12, 1.75, 0.80, "Veri")
ax.add_patch(FancyArrowPatch((SAG_X + 2.13, 2.52), (SAG_X + 3.10, 2.52),
             arrowstyle="-|>", mutation_scale=11, linewidth=1.2,
             color=MAVI, zorder=1))
kutu(fig, ax, SAG_X + 3.12, 1.90, 2.62, 1.24, "Yedek\n(ayrı kopya)",
     fs=8.2, bold=True)

ax.text(SAG_X + PANEL_W / 2, 0.82, "Ayrı bir kopya.",
        ha="center", va="center", fontsize=ALT_FS, color=GRI, zorder=2)
ax.text(SAG_X + PANEL_W / 2, 0.50, "Silinen dosya yedekte durur.",
        ha="center", va="center", fontsize=ALT_FS, color=GRI, zorder=2)

if "--kontrol" in sys.argv:
    sorun = 0
    denetim = [
        ("Telefon", 1.70, KUTU_FS), ("Dizüstü", 1.70, KUTU_FS),
        ("Tablet", 1.70, KUTU_FS), ("Bulut\nhesabı", 2.35, 8.2),
        ("Veri", 1.75, KUTU_FS), ("Yedek\n(ayrı kopya)", 2.62, 8.2),
        ("SENKRONİZASYON", PANEL_W - 0.3, BASLIK_FS),
        ("YEDEKLEME", PANEL_W - 0.3, BASLIK_FS),
        ("Birinde silinen, hepsinden silinir.", PANEL_W - 0.3, ALT_FS),
        ("Silinen dosya yedekte durur.", PANEL_W - 0.3, ALT_FS),
    ]
    for metin, genislik, fs in denetim:
        for satir in metin.split("\n"):
            if olc(fig, ax, satir, fs, fs >= 8.0) > genislik - 0.10:
                print("TAŞIYOR:", satir)
                sorun += 1
    print(f"şema: iki panel, {G} × {Y} cm")
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-senkronizasyon.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
