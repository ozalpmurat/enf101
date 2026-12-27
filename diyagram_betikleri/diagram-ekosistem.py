# 14. hafta: mobil ekosistemin ilişki diyagramı (12,6 cm basım genişliğine göre).
# Merkezde mobil işletim sistemi; solda cihaz üreticileri ve hizmetler;
# sağda (merkezle aynı hizada) tenteli uygulama mağazası ve onun sağında geliştiriciler.
# Kullanım: python3 diyagram_betikleri/diagram-ekosistem.py [--kontrol]
# Çıktı: hafta-14-mobil-giyilebilir/gorseller/diagram-ekosistem.png

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle, Wedge

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-14-mobil-giyilebilir" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 12.6, 4.0

MERKEZ = (3.85, 0.58, 1.90, 2.84)  # x, y, genişlik, yükseklik (dikey telefon)
SOL_KUTULAR = [
    # (x, y, w, h, başlık, gövde, merkeze ok başlangıcı, merkeze ok bitişi)
    (0.15, 2.75, 2.75, 1.05, "CİHAZ ÜRETİCİLERİ", "telefon, tablet",
     (2.90, 3.275), (3.82, 2.80)),
    (0.15, 0.20, 2.75, 1.05, "HİZMETLER", "bulut, hesap,\nödeme",
     (2.90, 0.725), (3.82, 1.40)),
]
MAGAZA = (6.70, 1.15, 2.80, 1.45)  # ana kutu; üstünde tenteli sundurma
GELISTIRICI = (9.95, 1.35, 2.50, 1.30)

BASLIK_FS, GOVDE_FS, MERKEZ_FS, ALT_FS = 6.2, 6.3, 7.4, 6.4
MAGAZA_FS, MAGAZA_ALT_FS = 6.8, 6.2


def olc(fig, ax, metin, fs, bold=False):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x0, _), (x1, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    return x1 - x0


def kutu(ax, x, y, w, h, baslik, govde, baslik_fs=BASLIK_FS,
         govde_fs=GOVDE_FS, baslik_y=None, govde_y=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                 boxstyle="round,pad=0.02,rounding_size=0.09",
                 linewidth=1.4, edgecolor=LAC, facecolor="white", zorder=2))
    ax.text(x + w / 2, baslik_y if baslik_y is not None else y + h - 0.32,
            baslik, ha="center", va="center", fontsize=baslik_fs, color=MAVI,
            fontweight="bold", linespacing=1.15, zorder=3)
    ax.text(x + w / 2, govde_y if govde_y is not None else y + 0.36,
            govde, ha="center", va="center", fontsize=govde_fs, color=GRI,
            linespacing=1.25, zorder=3)


fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, G)
ax.set_ylim(0, Y)
ax.axis("off")
ax.add_patch(FancyBboxPatch((0.08, 0.07), G - 0.16, Y - 0.14,
             boxstyle="round,pad=0.02,rounding_size=0.10",
             linewidth=0, facecolor=ZEMIN, zorder=0))

# Merkez: dikey telefon (mobil işletim sistemi)
mx, my, mw, mh = MERKEZ
ax.add_patch(FancyBboxPatch((mx, my), mw, mh,
             boxstyle="round,pad=0.02,rounding_size=0.20",
             linewidth=1.6, edgecolor=LAC, facecolor="white", zorder=2))
# Ekran
ax.add_patch(FancyBboxPatch((mx + 0.13, my + 0.28), mw - 0.26, mh - 0.56,
             boxstyle="round,pad=0.0,rounding_size=0.05",
             linewidth=0.7, edgecolor="#C3D2E7", facecolor="#F4F8FD", zorder=3))
# Hoparlör ve alt çubuk
ax.add_patch(FancyBboxPatch((mx + mw / 2 - 0.22, my + mh - 0.16), 0.44, 0.055,
             boxstyle="round,pad=0.0,rounding_size=0.025",
             linewidth=0, facecolor=LAC, zorder=4))
ax.add_patch(FancyBboxPatch((mx + mw / 2 - 0.25, my + 0.10), 0.50, 0.055,
             boxstyle="round,pad=0.0,rounding_size=0.025",
             linewidth=0, facecolor=LAC, zorder=4))
# Metinler
ax.text(mx + mw / 2, my + 1.72, "MOBİL\nİŞLETİM\nSİSTEMİ", ha="center",
        va="center", fontsize=MERKEZ_FS, color=MAVI, fontweight="bold",
        linespacing=1.25, zorder=5)
ax.text(mx + mw / 2, my + 0.76, "Android/iOS", ha="center", va="center",
        fontsize=ALT_FS, color=GRI, zorder=5)

# Sol kutular
for x, y, w, h, baslik, govde, ok0, ok1 in SOL_KUTULAR:
    kutu(ax, x, y, w, h, baslik, govde)
    ax.add_patch(FancyArrowPatch(ok0, ok1, arrowstyle="-|>",
                 mutation_scale=10, linewidth=1.2, color=MAVI,
                 shrinkA=0, shrinkB=0, zorder=1))

# Uygulama mağazası: merkezle aynı dikey hizada, üstünde çizgili sundurma
sx, sy, sw, sh = MAGAZA
kutu(ax, sx, sy, sw, sh, "UYGULAMA\nMAĞAZASI", "resmî indirme kanalı",
     baslik_fs=MAGAZA_FS, govde_fs=MAGAZA_ALT_FS,
     baslik_y=sy + 0.90, govde_y=sy + 0.34)
# Sundurma: lacivert-beyaz çizgili, alt kenarı tırtıklı
ay0, ay1 = sy + sh, sy + sh + 0.25
ax0, ax1 = sx - 0.05, sx + sw + 0.05
n = 7
serit = (ax1 - ax0) / n
for i in range(n):
    renk = MAVI if i % 2 == 0 else "white"
    x = ax0 + i * serit
    ax.add_patch(Rectangle((x, ay0), serit, ay1 - ay0, facecolor=renk,
                 edgecolor=LAC, linewidth=0.8, zorder=5))
    ax.add_patch(Wedge((x + serit / 2, ay0), serit / 2, 180, 360,
                 facecolor=renk, edgecolor=LAC, linewidth=0.8, zorder=5))
# Mağaza -> merkez (yatay)
ax.add_patch(FancyArrowPatch((sx - 0.03, 2.0), (mx + mw + 0.03, 2.0),
             arrowstyle="-|>", mutation_scale=10, linewidth=1.2,
             color=MAVI, shrinkA=0, shrinkB=0, zorder=1))

# Geliştiriciler: mağazanın sağında, aynı dikey hizada
gx, gy, gw, gh = GELISTIRICI
kutu(ax, gx, gy, gw, gh, "GELİŞTİRİCİLER", "uygulamaları\ngeliştirenler",
     baslik_y=gy + gh - 0.36, govde_y=gy + 0.42)
# Geliştiriciler -> mağaza (yatay, tek yönlü)
ax.add_patch(FancyArrowPatch((gx - 0.03, 2.0), (sx + sw + 0.03, 2.0),
             arrowstyle="-|>", mutation_scale=10, linewidth=1.2,
             color=MAVI, shrinkA=0, shrinkB=0, zorder=1))

if "--kontrol" in sys.argv:
    sorun = 0
    for x, y, w, h, baslik, govde, *_ in SOL_KUTULAR:
        if olc(fig, ax, baslik, BASLIK_FS, True) > w - 0.26:
            print("TAŞIYOR:", baslik)
            sorun += 1
        for satir in govde.split("\n"):
            if olc(fig, ax, satir, GOVDE_FS) > w - 0.26:
                print("TAŞIYOR:", satir)
                sorun += 1
    for satir in ("MOBİL", "İŞLETİM", "SİSTEMİ"):
        if olc(fig, ax, satir, MERKEZ_FS, True) > mw - 0.44:
            print("TAŞIYOR:", satir)
            sorun += 1
    if olc(fig, ax, "Android/iOS", ALT_FS) > mw - 0.44:
        print("TAŞIYOR: Android/iOS")
        sorun += 1
    for satir in ("UYGULAMA", "MAĞAZASI"):
        if olc(fig, ax, satir, MAGAZA_FS, True) > sw - 0.26:
            print("TAŞIYOR:", satir)
            sorun += 1
    if olc(fig, ax, "resmî indirme kanalı", MAGAZA_ALT_FS) > sw - 0.26:
        print("TAŞIYOR: resmî indirme kanalı")
        sorun += 1
    if olc(fig, ax, "GELİŞTİRİCİLER", BASLIK_FS, True) > gw - 0.26:
        print("TAŞIYOR: GELİŞTİRİCİLER")
        sorun += 1
    for satir in ("uygulamaları", "geliştirenler"):
        if olc(fig, ax, satir, GOVDE_FS) > gw - 0.26:
            print("TAŞIYOR:", satir)
            sorun += 1
    print(f"şema: merkez + {len(SOL_KUTULAR) + 2} kutu, {G} × {Y} cm")
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-ekosistem.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
