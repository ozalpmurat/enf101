# 14. hafta: akıllı cihazlar için üç kural (12,6 cm basım genişliğine göre).
# Kullanım: python3 diyagram_betikleri/diagram-akilli-cihaz-kurallari.py [--kontrol]
# Çıktı: hafta-14-mobil-giyilebilir/gorseller/diagram-akilli-cihaz-kurallari.png

import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", message=r"Glyph .* missing from current font")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Circle, FancyBboxPatch

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "hafta-14-mobil-giyilebilir" / "gorseller"

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
GRI = "#595959"

# Hazır ikonlar: Font Awesome (anahtar, güncelleme, güç).
_ikon_adaylari = [Path("/usr/share/fonts/truetype/font-awesome/fontawesome-webfont.ttf")]
_ikon_adaylari += list(Path("/usr/share/fonts").rglob("fontawesome-webfont.ttf"))
_font_dosyasi = next((p for p in _ikon_adaylari if p.exists()), None)
if _font_dosyasi is None:
    raise SystemExit("Font Awesome yazı tipi bulunamadı.")
IKON_FONT = FontProperties(fname=str(_font_dosyasi))
IKONLAR = ["\uf084", "\uf021", "\uf011"]  # key, refresh, power-off

plt.rcParams["font.family"] = "DejaVu Sans"

G, Y = 12.6, 3.8
KART_W = 3.82
BOSLUK = 0.30
SOL_X = (G - (3 * KART_W + 2 * BOSLUK)) / 2
KART_Y, KART_H = 0.14, 3.50

KURALLAR = [
    (
        "Varsayılan parolayı\ndeğiştirin",
        "Kolay tahmin edilen\nparolaları kullanmayın.",
    ),
    (
        "Yazılımı güncelleyin",
        "Üretici desteği biten\ncihazlar risklidir.",
    ),
    (
        "Kullanmıyorsanız\nkapatın veya kaldırın",
        "Kullanmadığınız cihaz\nveri toplar.",
    ),
]
BASLIK_FS, ALT_FS = 8.4, 7.2


def olc(fig, ax, metin, fs, bold=False):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    inv = ax.transData.inverted()
    (x0, _), (x1, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y0)])
    t.remove()
    return x1 - x0


fig = plt.figure(figsize=(G / 2.54, Y / 2.54), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, G)
ax.set_ylim(0, Y)
ax.axis("off")
ax.add_patch(FancyBboxPatch((0.06, 0.06), G - 0.12, Y - 0.12,
             boxstyle="round,pad=0.02,rounding_size=0.10",
             linewidth=0, facecolor=ZEMIN, zorder=0))

for i, (baslik, alt) in enumerate(KURALLAR, start=1):
    x = SOL_X + (i - 1) * (KART_W + BOSLUK)
    ax.add_patch(FancyBboxPatch((x, KART_Y), KART_W, KART_H,
                 boxstyle="round,pad=0.02,rounding_size=0.10",
                 linewidth=1.4, edgecolor=LAC, facecolor="white", zorder=2))
    # Numara
    ax.add_patch(Circle((x + 0.40, KART_Y + KART_H - 0.40), 0.20,
                 facecolor=MAVI, edgecolor="none", zorder=6))
    ax.text(x + 0.40, KART_Y + KART_H - 0.40, str(i), ha="center", va="center",
            fontsize=8.2, color="white", fontweight="bold", zorder=7)
    # İkon
    cx, cy = x + KART_W / 2, KART_Y + KART_H - 0.95
    ax.text(cx, cy, IKONLAR[i - 1], ha="center", va="center",
            fontsize=26, color=MAVI, fontproperties=IKON_FONT, zorder=5)
    # Metinler
    ax.text(x + KART_W / 2, KART_Y + 1.62, baslik, ha="center", va="center",
            fontsize=BASLIK_FS, color=LAC, fontweight="bold",
            linespacing=1.18, zorder=5)
    ax.text(x + KART_W / 2, KART_Y + 0.72, alt, ha="center", va="center",
            fontsize=ALT_FS, color=GRI, linespacing=1.3, zorder=5)

if "--kontrol" in sys.argv:
    sorun = 0
    ic = KART_W - 0.26
    for baslik, alt in KURALLAR:
        for satir in baslik.split("\n"):
            if olc(fig, ax, satir, BASLIK_FS, True) > ic:
                print("TAŞIYOR:", satir)
                sorun += 1
        for satir in alt.split("\n"):
            if olc(fig, ax, satir, ALT_FS) > ic:
                print("TAŞIYOR:", satir)
                sorun += 1
    print(f"şema: {len(KURALLAR)} kural kartı, {G} × {Y} cm")
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-akilli-cihaz-kurallari.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
