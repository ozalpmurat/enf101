# 12. hafta: geleneksel programlama ile makine öğrenmesi farkı.
# Sol panel: KURALLAR (insan yazar) + VERİ → CEVAP.
# Sağ panel: VERİ (örnekler + etiketler) → MODEL.
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-geleneksel-vs-ml.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-geleneksel-vs-ml.py --kontrol  # yazı taşması denetimi
#
# Çıktı: hafta-12-yapay-zeka-okuryazarligi/gorseller/diagram-geleneksel-vs-ml.png
#
# Şemanın içine başlık yazılmaz (AGENTS.md §8). Panel başlıkları ("GELENEKSEL
# PROGRAMLAMA", "MAKİNE ÖĞRENMESİ") bölüm etiketidir, şekil başlığı değildir.
# Şema, ders notundaki "kuralları insan yazar / kurallar örneklerden çıkarılır"
# ayrımını iki komşu akış hâlinde gösterir.

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-12-yapay-zeka-okuryazarligi" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
ACIK = "#DCE7F5"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 18.0, 7.0
M, ARA = 0.4, 0.7
PANEL_W = (G - 2 * M - ARA) / 2
PANEL_H, PANEL_Y = Y - 2 * M, M
BANT_H = 1.0

BASLIK_FS, KUTU_FS, ALT_FS, ARTI_FS = 11.5, 11, 9, 18
IC_PAY = 0.35

IC_GIRIS_Y, IC_GIRIS_H = 4.15, 1.4
CIKIS_Y, CIKIS_H = 1.05, 1.5

# her panel: (başlık, [girişler (başlık, alt), ...], çıkış (başlık, alt))
# Geleneksel programlamada iki giriş vardır (kurallar + veri). Makine
# öğrenmesinde ise giriş tek şeydir — "veri" — ama o veri örnekler ve
# etiketler olmak üzere iki parçadan oluşur; bu yüzden tek kutu çizilir.
SAG_SOL = ("GELENEKSEL PROGRAMLAMA",
           [("KURALLAR", "insan yazar"), ("VERİ", "girdi")],
           ("CEVAP", None))
SAG_SAG = ("MAKİNE ÖĞRENMESİ",
           [("VERİ", "örnekler + etiketler")],
           ("MODEL", "kuralları örneklerden öğrenir"))


def metin_olc(fig, ax, metin, fs, bold):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x1, _), (x2, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    return x2 - x1


def kutu(ax, x, y, w, h, metin, alt=None, kenar=LAC, zemin=ZEMIN):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                 boxstyle="round,pad=0.02,rounding_size=0.14",
                 linewidth=1.6, edgecolor=kenar, facecolor=zemin, zorder=2))
    cy = y + h / 2
    ax.text(x + w / 2, cy + (0.22 if alt else 0), metin, ha="center",
            va="center", fontsize=KUTU_FS, color=kenar, fontweight="bold", zorder=3)
    if alt:
        ax.text(x + w / 2, cy - 0.38, alt, ha="center", va="center",
                fontsize=ALT_FS, color=GRI, zorder=3)


def panel(ax, x, veri):
    baslik, girisler, cikis = veri
    ax.add_patch(FancyBboxPatch((x, PANEL_Y), PANEL_W, PANEL_H,
                 boxstyle="round,pad=0.02,rounding_size=0.18",
                 linewidth=1.9, edgecolor=LAC, facecolor="white", zorder=1))
    ax.text(x + PANEL_W / 2, PANEL_Y + PANEL_H - BANT_H / 2, baslik,
            ha="center", va="center", fontsize=BASLIK_FS, color=LAC,
            fontweight="bold", zorder=3)
    # giriş kutuları: tek girişte bir kutu, iki girişte aralarında "+"
    ic = PANEL_W - 2 * 0.45
    if len(girisler) == 1:
        kutu(ax, x + 0.45, IC_GIRIS_Y, ic, IC_GIRIS_H,
             girisler[0][0], girisler[0][1])
    else:
        kw = (ic - 0.5) / 2
        x1 = x + 0.45
        x2 = x1 + kw + 0.5
        kutu(ax, x1, IC_GIRIS_Y, kw, IC_GIRIS_H, girisler[0][0], girisler[0][1])
        kutu(ax, x2, IC_GIRIS_Y, kw, IC_GIRIS_H, girisler[1][0], girisler[1][1])
        ax.text(x + PANEL_W / 2, IC_GIRIS_Y + IC_GIRIS_H / 2, "+", ha="center",
                va="center", fontsize=ARTI_FS, color=MAVI, fontweight="bold", zorder=4)
    # aşağı ok
    ax.add_patch(FancyArrowPatch((x + PANEL_W / 2, IC_GIRIS_Y),
                                 (x + PANEL_W / 2, CIKIS_Y + CIKIS_H),
                                 arrowstyle="-|>", mutation_scale=18,
                                 linewidth=2.2, color=MAVI, zorder=3))
    # çıkış kutusu
    cw = PANEL_W - 2 * 1.05
    kutu(ax, x + 1.05, CIKIS_Y, cw, CIKIS_H, cikis[0], cikis[1],
         kenar=MAVI, zemin=ACIK)


def kur():
    fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, G)
    ax.set_ylim(0, Y)
    ax.axis("off")
    panel(ax, M, SAG_SOL)
    panel(ax, M + PANEL_W + ARA, SAG_SAG)
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    ic = PANEL_W - 2 * 0.45
    kw = (ic - 0.5) / 2
    cw = PANEL_W - 2 * 1.05
    for veri in (SAG_SOL, SAG_SAG):
        baslik, girisler, cikis = veri
        g = metin_olc(fig, ax, baslik, BASLIK_FS, True)
        if g > PANEL_W - 2 * IC_PAY:
            print(f"TAŞIYOR  panel başlığı: {g:.2f} > {PANEL_W - 2 * IC_PAY:.2f}  ({baslik})")
            sorun += 1
        genislik = ic if len(girisler) == 1 else kw
        for metin, alt in girisler:
            g = metin_olc(fig, ax, metin, KUTU_FS, True)
            if g > genislik - 2 * IC_PAY:
                print(f"TAŞIYOR  giriş: {g:.2f} > {genislik - 2 * IC_PAY:.2f}  ({metin})")
                sorun += 1
            if alt:
                g = metin_olc(fig, ax, alt, ALT_FS, False)
                if g > genislik - 2 * IC_PAY:
                    print(f"TAŞIYOR  giriş alt: {g:.2f} > {genislik - 2 * IC_PAY:.2f}  ({alt})")
                    sorun += 1
        g = metin_olc(fig, ax, cikis[0], KUTU_FS, True)
        if g > cw - 2 * IC_PAY:
            print(f"TAŞIYOR  çıkış: {g:.2f} > {cw - 2 * IC_PAY:.2f}  ({cikis[0]})")
            sorun += 1
        if cikis[1]:
            g = metin_olc(fig, ax, cikis[1], ALT_FS, False)
            if g > cw - 2 * IC_PAY:
                print(f"TAŞIYOR  çıkış alt: {g:.2f} > {cw - 2 * IC_PAY:.2f}  ({cikis[1]})")
                sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-geleneksel-vs-ml.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
