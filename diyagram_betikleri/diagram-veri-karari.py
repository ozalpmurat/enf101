# 13. hafta: "Bu bilgiyi araca yazabilir miyim?" karar akışı (12 cm basım için).
# Dört soru tek satırda, sonuç kutusu altta sağda; "YAZMA" şeridi altta solda.
# Kullanım: python3 diyagram_betikleri/diagram-veri-karari.py [--kontrol]
# Çıktı: hafta-13-uretici-yapay-zeka/gorseller/diagram-veri-karari.png

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-13-uretici-yapay-zeka" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
GRI = "#595959"
KIRMIZI = "#9E2B2B"
ACIK_KIRMIZI = "#F3DEDE"
YESIL = "#2E6B3E"

plt.rcParams["font.family"] = "DejaVu Sans"
G, Y = 12.2, 4.8
KUTU_W, KUTU_H = 2.75, 1.55
BOSLUK, SOL_X = 0.22, 0.18
KUTU_Y = 2.70
SERIT_Y, SERIT_H = 0.95, 0.75
SERIT_SAG = 9.00
YAZ_X, YAZ_W = 9.35, 2.60
SORU_FS, ETIKET_FS = 8.0, 7.2

SORULAR = [
    "Kişisel\nveri mi?",
    "Başkasının\nbilgisi mi?",
    "Yayımlanmamış\nkurumsal\nbelge mi?",
    "Parola veya\nerişim\nbilgisi mi?",
]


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

ax.add_patch(FancyBboxPatch((SOL_X, SERIT_Y), SERIT_SAG - SOL_X, SERIT_H,
             boxstyle="round,pad=0.02,rounding_size=0.08",
             linewidth=1.4, edgecolor=KIRMIZI, facecolor=ACIK_KIRMIZI, zorder=2))
ax.text((SOL_X + SERIT_SAG) / 2, SERIT_Y + SERIT_H / 2,
        "Birine EVET dediysen o bilgiyi yazma.", ha="center", va="center",
        fontsize=7.8, color=KIRMIZI, fontweight="bold", zorder=3)

ax.add_patch(FancyBboxPatch((YAZ_X, SERIT_Y), YAZ_W, SERIT_H,
             boxstyle="round,pad=0.02,rounding_size=0.08",
             linewidth=0, facecolor=LAC, zorder=2))
ax.text(YAZ_X + YAZ_W / 2, SERIT_Y + SERIT_H / 2, "HEPSİ HAYIR\n→ YAZ",
        ha="center", va="center", fontsize=7.8, color="white",
        fontweight="bold", linespacing=1.35, zorder=3)

for i, soru in enumerate(SORULAR):
    x = SOL_X + i * (KUTU_W + BOSLUK)
    ax.add_patch(FancyBboxPatch((x, KUTU_Y), KUTU_W, KUTU_H,
                 boxstyle="round,pad=0.02,rounding_size=0.08",
                 linewidth=1.4, edgecolor=LAC, facecolor="white", zorder=2))
    ax.text(x + KUTU_W / 2, KUTU_Y + KUTU_H / 2, soru, ha="center", va="center",
            fontsize=SORU_FS, color=LAC, fontweight="bold", linespacing=1.4,
            zorder=3)
    if i < 3:
        ax.add_patch(FancyArrowPatch((x + KUTU_W / 2, KUTU_Y - 0.04),
                     (x + KUTU_W / 2, SERIT_Y + SERIT_H + 0.04),
                     arrowstyle="-|>", mutation_scale=11, linewidth=1.2,
                     color=KIRMIZI, zorder=1))
        ax.text(x + KUTU_W / 2 + 0.10, (KUTU_Y + SERIT_Y + SERIT_H) / 2, "evet",
                ha="left", va="center", fontsize=ETIKET_FS, color=KIRMIZI,
                style="italic", zorder=3)
    if i < len(SORULAR) - 1:
        ax.add_patch(FancyArrowPatch((x + KUTU_W + 0.03, KUTU_Y + KUTU_H / 2),
                     (x + KUTU_W + BOSLUK - 0.03, KUTU_Y + KUTU_H / 2),
                     arrowstyle="-|>", mutation_scale=11, linewidth=1.2,
                     color=GRI, zorder=1))
        ax.text(x + KUTU_W + BOSLUK / 2, KUTU_Y + KUTU_H + 0.14, "hayır",
                ha="center", va="center", fontsize=ETIKET_FS, color=GRI,
                style="italic", zorder=3)

q4x = SOL_X + 3 * (KUTU_W + BOSLUK) + KUTU_W / 2
ax.add_patch(FancyArrowPatch((q4x - 0.65, KUTU_Y - 0.04),
             (SERIT_SAG - 0.06, SERIT_Y + SERIT_H + 0.04),
             arrowstyle="-|>", mutation_scale=11, linewidth=1.2,
             color=KIRMIZI, zorder=1))
ax.text(q4x - 1.10, SERIT_Y + SERIT_H + 0.55, "evet", ha="left", va="center",
        fontsize=ETIKET_FS, color=KIRMIZI, style="italic", zorder=3)
ax.add_patch(FancyArrowPatch((q4x + 0.22, KUTU_Y - 0.04),
             (YAZ_X + YAZ_W / 2, SERIT_Y + SERIT_H + 0.04),
             arrowstyle="-|>", mutation_scale=11, linewidth=1.2,
             color=YESIL, zorder=1))
ax.text(q4x + 0.30, (KUTU_Y + SERIT_Y + SERIT_H) / 2 + 0.12, "hayır",
        ha="left", va="center", fontsize=ETIKET_FS, color=GRI, style="italic",
        zorder=3)

ax.text(SOL_X, 0.35, "Yer tutucu kullan: Ahmet Yılmaz → A. Y.",
        ha="left", va="center", fontsize=7.8, color=GRI, zorder=3)

if "--kontrol" in sys.argv:
    sorun = 0
    for soru in SORULAR:
        for satir in soru.split("\n"):
            if olc(fig, ax, satir, SORU_FS, True) > KUTU_W - 0.24:
                print("TAŞIYOR soru:", satir)
                sorun += 1
    if olc(fig, ax, "Birine EVET dediysen o bilgiyi yazma.", 7.8, True) > SERIT_SAG - SOL_X - 0.35:
        print("TAŞIYOR şerit")
        sorun += 1
    if max(olc(fig, ax, t, 7.8, True) for t in ("HEPSİ HAYIR", "→ YAZ")) > YAZ_W - 0.2:
        print("TAŞIYOR YAZ")
        sorun += 1
    print(f"şema: 4+1, {G} cm")
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-veri-karari.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
