# 13. hafta: kaynak künyesinin doğrulanması (12 cm basım genişliğine göre çizim).
# Kullanım: python3 diyagram_betikleri/diagram-kaynak-dogrulama.py [--kontrol]
# Çıktı: hafta-13-uretici-yapay-zeka/gorseller/diagram-kaynak-dogrulama.png
# Temsilî örnektir; belirli bir sohbet uygulamasının ekran görüntüsü değildir.
# Gömülü başlık yok (AGENTS.md §8).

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
G, Y = 12.2, 5.0

SOL_X, SOL_W = 0.25, 5.25
SAG_X, SAG_W = 6.65, 5.30
KART_Y, KART_H = 0.95, 3.95

BASLIK_FS = 8.6
GOVDE_FS = 8.8
KUCUK_FS = 7.6
SONUC_FS = 12.0
ALT_FS = 8.8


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

# Sol kart: modelin verdiği künye
ax.add_patch(FancyBboxPatch((SOL_X, KART_Y), SOL_W, KART_H,
             boxstyle="round,pad=0.02,rounding_size=0.14",
             linewidth=1.3, edgecolor=GRI, facecolor="#F2F2F2", zorder=1))
ax.text(SOL_X + SOL_W / 2, KART_Y + KART_H - 0.44, "MODELİN CEVABI",
        ha="center", va="center", fontsize=BASLIK_FS, color=GRI,
        fontweight="bold", zorder=3)
ax.text(SOL_X + 0.38, KART_Y + KART_H - 1.08, "Bu bilginin kaynağı:",
        ha="left", va="center", fontsize=KUCUK_FS, color=GRI, zorder=3)
kurdele = [
    ("A. Yılmaz (2019),", LAC, True),
    ('"Örnek Makale Adı",', LAC, False),
    ("Örnek Dergi, 12(3), s. 45.", LAC, False),
]
for i, (metin, renk, kalin) in enumerate(kurdele):
    ax.text(SOL_X + 0.38, KART_Y + KART_H - 1.58 - i * 0.48, metin,
            ha="left", va="center", fontsize=GOVDE_FS, color=renk,
            fontweight="bold" if kalin else "normal", zorder=3)

etiket = "TEMSİLÎ ÖRNEK"
etiket_gen = olc(fig, ax, etiket, KUCUK_FS, True) + 0.45
ax.add_patch(FancyBboxPatch((SOL_X + SOL_W / 2 - etiket_gen / 2, KART_Y + 0.18),
             etiket_gen, 0.36,
             boxstyle="round,pad=0.02,rounding_size=0.08",
             linewidth=0, facecolor="#E2E2E2", zorder=2))
ax.text(SOL_X + SOL_W / 2, KART_Y + 0.36, etiket, ha="center", va="center",
        fontsize=KUCUK_FS, color=GRI, fontweight="bold", zorder=3)

# Sağ kart: aramada bulunamadı
ax.add_patch(FancyBboxPatch((SAG_X, KART_Y), SAG_W, KART_H,
             boxstyle="round,pad=0.02,rounding_size=0.14",
             linewidth=1.3, edgecolor=MAVI, facecolor=ZEMIN, zorder=1))
ax.text(SAG_X + SAG_W / 2, KART_Y + KART_H - 0.44, "ARAMADA",
        ha="center", va="center", fontsize=BASLIK_FS, color=MAVI,
        fontweight="bold", zorder=3)

# Arama çubuğu
BAR_X, BAR_W, BAR_H = SAG_X + 0.30, SAG_W - 0.60, 0.48
BAR_Y = KART_Y + KART_H - 1.20
ax.add_patch(FancyBboxPatch((BAR_X, BAR_Y), BAR_W, BAR_H,
             boxstyle="round,pad=0.02,rounding_size=0.12",
             linewidth=1.1, edgecolor=MAVI, facecolor="white", zorder=2))
bx = BAR_X + 0.20
by = BAR_Y + BAR_H / 2
ax.add_patch(Circle((bx + 0.09, by + 0.03), 0.07, fill=False,
             edgecolor=GRI, linewidth=1.0, zorder=3))
ax.plot([bx + 0.14, bx + 0.22], [by - 0.02, by - 0.10], color=GRI,
        linewidth=1.0, zorder=3)
ax.text(BAR_X + 0.40, by, '"Örnek Makale Adı" Yılmaz',
        ha="left", va="center", fontsize=KUCUK_FS, color=GRI, zorder=3)

ax.text(SAG_X + SAG_W / 2, KART_Y + 1.55, "0 sonuç",
        ha="center", va="center", fontsize=SONUC_FS, color=LAC,
        fontweight="bold", zorder=3)
ax.text(SAG_X + SAG_W / 2, KART_Y + 1.02, "Bu künye aramada bulunamadı.",
        ha="center", va="center", fontsize=8.2, color=GRI, zorder=3)

# Kartlar arası ok
ax.add_patch(FancyArrowPatch((SOL_X + SOL_W + 0.08, KART_Y + KART_H / 2),
             (SAG_X - 0.08, KART_Y + KART_H / 2),
             arrowstyle="-|>", mutation_scale=16, linewidth=1.7,
             color=MAVI, zorder=2))

# Alt sonuç şeridi
ax.add_patch(FancyBboxPatch((SOL_X, 0.16), G - 2 * SOL_X, 0.55,
             boxstyle="round,pad=0.02,rounding_size=0.10",
             linewidth=0, facecolor=ZEMIN, zorder=1))
ax.text(G / 2, 0.435, "Doğrulanamayan künye kaynak sayılmaz.",
        ha="center", va="center", fontsize=ALT_FS, color=LAC,
        fontweight="bold", zorder=3)

if "--kontrol" in sys.argv:
    sorun = 0
    kontroller = [
        ("MODELİN CEVABI", BASLIK_FS, True, SOL_W - 0.30),
        ("ARAMADA", BASLIK_FS, True, SAG_W - 0.30),
        ("Bu bilginin kaynağı:", KUCUK_FS, False, SOL_W - 0.55),
        *[(m, GOVDE_FS, b, SOL_W - 0.55) for m, _, b in kurdele],
        ("TEMSİLÎ ÖRNEK", KUCUK_FS, True, SOL_W - 0.50),
        ('"Örnek Makale Adı" Yılmaz', KUCUK_FS, False, BAR_W - 0.60),
        ("0 sonuç", SONUC_FS, True, SAG_W - 0.40),
        ("Bu künye aramada bulunamadı.", 8.2, False, SAG_W - 0.30),
        ("Doğrulanamayan künye kaynak sayılmaz.", ALT_FS, True, G - 2 * SOL_X - 0.40),
    ]
    for metin, fs, kalin, sinir in kontroller:
        if olc(fig, ax, metin, fs, kalin) > sinir:
            print("TAŞIYOR:", metin)
            sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-kaynak-dogrulama.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
