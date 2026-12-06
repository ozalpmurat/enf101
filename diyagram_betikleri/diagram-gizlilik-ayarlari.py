# 11. hafta: sosyal medya gizlilik ayarları — temsilî ayarlar panosu.
# Gerçek bir uygulamanın ekran görüntüsü değil; kavramı gösteren kendi çizimimiz.
#
# Kullanım:
#   python3 diyagram_betikleri/diagram-gizlilik-ayarlari.py            # PNG üretir
#   python3 diyagram_betikleri/diagram-gizlilik-ayarlari.py --kontrol  # yazı denetimi
#
# Çıktı: hafta-11-kisisel-veriler-etik/gorseller/diagram-gizlilik-ayarlari.png
#
# Şemanın içine genel başlık yazılmaz (AGENTS.md §8); "Gizlilik" yazısı
# çizilen ekranın başlığıdır, şekil başlığı değildir.

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-11-kisisel-veriler-etik" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
GRI = "#595959"
KIRIK = "#C9D3E0"
YESIL = "#2E6B3E"

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 13.0, 6.8
BASLIK_FS, ETIKET_FS, DEGER_FS = 12.5, 10.5, 10
IC_PAY = 0.3

# (etiket, sağdaki değer, denetim türü) — denetim: "chevron" | "on" | "off"
SATIRLAR = [
    ("Kimler görebilir?", "Yalnızca arkadaşlar", "chevron"),
    ("Konum paylaşımı", "", "off"),
    ("Etiketleme onayı", "", "on"),
    ("Eski paylaşımlar", "Gözden geçir", "chevron"),
    ("Bağlı uygulamalar", "3 uygulama", "chevron"),
]
SATIR_ARASI = 1.0
UST = Y - 2.3


def metin_olc(fig, ax, metin, fs, bold):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x1, _), (x2, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    t.remove()
    return x2 - x1


def anahtar(ax, x, cy, acik):
    tw, th = 0.95, 0.5
    renk = MAVI if acik else KIRIK
    ax.add_patch(FancyBboxPatch((x, cy - th / 2), tw, th,
                 boxstyle="round,pad=0.0,rounding_size=0.25",
                 linewidth=0, facecolor=renk, zorder=4))
    cxx = x + tw - th / 2 if acik else x + th / 2
    ax.add_patch(Circle((cxx, cy), th / 2 - 0.045, linewidth=0, facecolor="white", zorder=5))


def kur():
    fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, G)
    ax.set_ylim(0, Y)
    ax.axis("off")

    # ekran çerçevesi
    ax.add_patch(FancyBboxPatch((0.3, 0.3), G - 0.6, Y - 0.6,
                 boxstyle="round,pad=0.02,rounding_size=0.2",
                 linewidth=1.4, edgecolor=KIRIK, facecolor="white", zorder=1))

    # ekran başlığı
    ax.text(0.9, Y - 1.05, "\u2039", ha="left", va="center", fontsize=16,
            color=GRI, zorder=3)
    ax.text(1.5, Y - 1.05, "Gizlilik", ha="left", va="center", fontsize=BASLIK_FS,
            color=LAC, fontweight="bold", zorder=3)
    ax.plot([0.7, G - 0.7], [Y - 1.65, Y - 1.65], color=KIRIK, linewidth=1.0, zorder=2)

    for i, (etiket, deger, denetim) in enumerate(SATIRLAR):
        cy = UST - i * SATIR_ARASI
        if i > 0:
            ax.plot([0.9, G - 0.9], [cy + SATIR_ARASI / 2, cy + SATIR_ARASI / 2],
                    color="#E7ECF3", linewidth=0.8, zorder=2)
        ax.text(0.9, cy, etiket, ha="left", va="center", fontsize=ETIKET_FS,
                color=LAC, zorder=3)
        if denetim == "chevron":
            ax.text(G - 1.35, cy, deger, ha="right", va="center", fontsize=DEGER_FS,
                    color=GRI, zorder=3)
            ax.text(G - 0.95, cy, "\u203a", ha="center", va="center", fontsize=14,
                    color=KIRIK, zorder=3)
        else:
            anahtar(ax, G - 1.9, cy, denetim == "on")
    return fig, ax


def kontrol(fig, ax):
    sorun = 0
    sag_x = G - 1.9  # denetimlerin sol kenarı
    for etiket, deger, denetim in SATIRLAR:
        g = metin_olc(fig, ax, etiket, ETIKET_FS, False)
        if 0.9 + g > sag_x - 0.3:
            print(f"TAŞIYOR  etiket: {etiket}")
            sorun += 1
        if deger:
            g = metin_olc(fig, ax, deger, DEGER_FS, False)
            if G - 1.35 - g < 0.9 + metin_olc(fig, ax, etiket, ETIKET_FS, False) + 0.4:
                print(f"TAŞIYOR  değer: {deger}")
                sorun += 1
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    return sorun


fig, ax = kur()
if "--kontrol" in sys.argv:
    raise SystemExit(1 if kontrol(fig, ax) else 0)

cikti = HEDEF / "diagram-gizlilik-ayarlari.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
