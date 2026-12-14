# 13. hafta: tek istemin beş bileşeni (12 cm basım genişliğine göre çizim).
# Kullanım: python3 diyagram_betikleri/diagram-istem-parcalari.py [--kontrol]
# Çıktı: hafta-13-uretici-yapay-zeka/gorseller/diagram-istem-parcalari.png

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-13-uretici-yapay-zeka" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"
G, Y = 11.8, 6.7
SOL_X = 0.55
KUTU_H = 0.85
SATIRLAR_Y = [5.70, 4.25, 2.80, 1.35]
ARA = 0.28
METIN_FS, ETIKET_FS = 9.0, 8.2

PARCALAR = [
    ("GÖREV", "Bilgi güvenliğini anlatan üç ana başlık öner.", LAC, "#DCE7F5", 0, 0),
    ("BAĞLAM", "Hedef kitle, teknik bilgisi olmayan birinci sınıf öğrencileri.",
     MAVI, "#E3EDF8", 1, 0),
    ("BİÇİM", "Madde madde yaz;", "#4A7FBF", "#E9F0F8", 2, 0),
    ("UZUNLUK", "her başlık en fazla 12 kelime olsun.", "#6E93BC", "#EFF4FA", 2, 1),
    ("ÖRNEK", "Şu tonda yaz: 'Konuyu gündelik bir örnekle anlat.'",
     GRI, "#EFEFEF", 3, 0),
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

gen = {(s, i): olc(fig, ax, m, METIN_FS) + 0.70
       for _, m, _, _, s, i in PARCALAR}
satir_gen = []
for s in range(4):
    anahtarlar = [k for k in gen if k[0] == s]
    satir_gen.append(sum(gen[k] for k in anahtarlar) + ARA * (len(anahtarlar) - 1))

for etiket, metin, renk, zemin, satir, sira in PARCALAR:
    y = SATIRLAR_Y[satir]
    x = (G - satir_gen[satir]) / 2 + sum(
        gen[k] for k in gen if k[0] == satir and k[1] < sira) + ARA * sira
    w = gen[(satir, sira)]
    ax.add_patch(FancyBboxPatch((x, y - KUTU_H / 2), w, KUTU_H,
                 boxstyle="round,pad=0.02,rounding_size=0.08",
                 linewidth=1.2, edgecolor=renk, facecolor=zemin, zorder=2))
    ax.text(x + w / 2, y, metin, ha="center", va="center", fontsize=METIN_FS,
            color=renk, zorder=3)
    ax.text(x, y + KUTU_H / 2 + 0.16, etiket, ha="left", va="bottom",
            fontsize=ETIKET_FS, color=renk, fontweight="bold", zorder=3)

if "--kontrol" in sys.argv:
    sorun = 0
    for i, g in enumerate(satir_gen):
        if g > G - 0.4:
            print(f"TAŞIYOR satır {i + 1}: {g:.2f} > {G - 0.4:.2f}")
            sorun += 1
    print("satır genişlikleri: " + ", ".join(f"{g:.2f}" for g in satir_gen))
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-istem-parcalari.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
