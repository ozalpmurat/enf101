# 13. hafta: zayıf ve güçlü istem (12 cm basım genişliğine göre çizim).
# Kullanım: python3 diyagram_betikleri/diagram-istem.py [--kontrol]
# Çıktı: hafta-13-uretici-yapay-zeka/gorseller/diagram-istem.png
# Gömülü başlık yok (AGENTS.md §8). Güçlü istem metni not ve sunuyla birebir aynı.

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-13-uretici-yapay-zeka" / "gorseller"

LAC = "#1F3864"
ZEMIN = "#EDF2F9"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"
G, Y = 12.0, 4.8
ZAYIF_X, ZAYIF_W = 0.30, 4.25
GUCLU_X, GUCLU_W = 4.85, 6.85
KUTU_Y, KUTU_H = 0.30, 4.20
BASLIK_FS, SOZ_FS, ALT_FS, GUCLU_FS = 10.5, 10.5, 7.8, 8.4
IC_PAY = 0.35

ZAYIF_SOZ = '"Bana ödev yaz."'
ZAYIF_ALT = ["Görev belirsiz", "Bağlam yok", "Biçim, uzunluk, örnek yok"]
GUCLU = ("Bilgi güvenliğini anlatan üç ana başlık öner. Hedef kitle, teknik "
         "bilgisi olmayan birinci sınıf öğrencileri. Madde madde yaz; her "
         "başlık en fazla 12 kelime olsun. Şu tonda yaz: 'Konuyu gündelik bir "
         "örnekle anlat.'")


def olc(fig, ax, metin, fs, bold=False):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x0, _), (x1, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    return x1 - x0


def sar(fig, ax, metin, fs, azami):
    kelimeler, satirlar, satir = metin.split(), [], ""
    for k in kelimeler:
        deneme = (satir + " " + k).strip()
        if satir and olc(fig, ax, deneme, fs) > azami:
            satirlar.append(satir)
            satir = k
        else:
            satir = deneme
    if satir:
        satirlar.append(satir)
    return satirlar


fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, G)
ax.set_ylim(0, Y)
ax.axis("off")

ax.add_patch(FancyBboxPatch((ZAYIF_X, KUTU_Y), ZAYIF_W, KUTU_H,
             boxstyle="round,pad=0.02,rounding_size=0.12",
             linewidth=1.5, edgecolor=GRI, facecolor="#F2F2F2", zorder=2))
zx = ZAYIF_X + ZAYIF_W / 2
ax.text(zx, KUTU_Y + KUTU_H - 0.55, "ZAYIF İSTEM", ha="center", va="center",
        fontsize=BASLIK_FS, color=GRI, fontweight="bold", zorder=3)
ax.text(zx, KUTU_Y + KUTU_H - 1.55, ZAYIF_SOZ, ha="center", va="center",
        fontsize=SOZ_FS, color=LAC, fontweight="bold", zorder=3)
for i, s in enumerate(ZAYIF_ALT):
    ax.text(zx, KUTU_Y + 1.20 - i * 0.40, s, ha="center", va="center",
            fontsize=ALT_FS, color=GRI, zorder=3)

ax.add_patch(FancyBboxPatch((GUCLU_X, KUTU_Y), GUCLU_W, KUTU_H,
             boxstyle="round,pad=0.02,rounding_size=0.12",
             linewidth=1.5, edgecolor=LAC, facecolor=ZEMIN, zorder=2))
ax.text(GUCLU_X + GUCLU_W / 2, KUTU_Y + KUTU_H - 0.55, "GÜÇLÜ İSTEM",
        ha="center", va="center", fontsize=BASLIK_FS, color=LAC,
        fontweight="bold", zorder=3)
satirlar = sar(fig, ax, GUCLU, GUCLU_FS, GUCLU_W - 2 * IC_PAY)
for i, s in enumerate(satirlar):
    ax.text(GUCLU_X + IC_PAY, KUTU_Y + KUTU_H - 1.10 - i * 0.38, s,
            ha="left", va="center", fontsize=GUCLU_FS, color="#222222", zorder=3)

if "--kontrol" in sys.argv:
    sorun = 0
    for m, fs, b, sinir in ((ZAYIF_SOZ, SOZ_FS, True, ZAYIF_W - 0.4),
                            ("ZAYIF İSTEM", BASLIK_FS, True, ZAYIF_W - 0.4)):
        if olc(fig, ax, m, fs, b) > sinir:
            print("TAŞIYOR zayıf:", m)
            sorun += 1
    for s in ZAYIF_ALT:
        if olc(fig, ax, s, ALT_FS) > ZAYIF_W - 0.4:
            print("TAŞIYOR zayıf alt:", s)
            sorun += 1
    for s in satirlar:
        if olc(fig, ax, s, GUCLU_FS) > GUCLU_W - 2 * IC_PAY:
            print("TAŞIYOR güçlü:", s)
            sorun += 1
    if KUTU_Y + KUTU_H - 1.10 - (len(satirlar) - 1) * 0.38 < KUTU_Y + 0.2:
        print("TAŞIYOR dikey")
        sorun += 1
    print(f"güçlü istem {len(satirlar)} satır")
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-istem.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
