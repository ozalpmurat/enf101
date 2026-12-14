# 14. hafta: IoT veri akışı ve her adımdaki risk (12,6 cm basım genişliğine göre).
# Kullanım: python3 diyagram_betikleri/diagram-iot-akis.py [--kontrol]
# Çıktı: hafta-14-mobil-giyilebilir/gorseller/diagram-iot-akis.png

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

G, Y = 12.6, 3.6
KART_W = 2.72
BOSLUK = 0.48
SOL_X = 0.14
KART_Y, KART_H = 0.95, 2.42

ADIMLAR = [
    ("CİHAZ", "kamera, priz,\nasistan, termostat", "risk: varsayılan\nparola"),
    ("EV AĞI", "yönlendirici;\ncihazlar aynı ağda", "risk: eski\nyazılım"),
    ("BULUT", "üreticinin\nsunucusu", "risk: sürekli\nveri toplama"),
    ("UYGULAMA", "uygulama,\nüçüncü taraflar", "risk: kimler\nerişiyor?"),
]
BASLIK_FS, GOVDE_FS, RISK_FS = 8.2, 7.2, 7.2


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
ax.add_patch(FancyBboxPatch((0.08, 0.07), G - 0.16, Y - 0.14,
             boxstyle="round,pad=0.02,rounding_size=0.10",
             linewidth=0, facecolor=ZEMIN, zorder=0))

for i, (baslik, govde, risk) in enumerate(ADIMLAR):
    x = SOL_X + i * (KART_W + BOSLUK)
    ax.add_patch(FancyBboxPatch((x, KART_Y), KART_W, KART_H,
                 boxstyle="round,pad=0.02,rounding_size=0.09",
                 linewidth=1.4, edgecolor=LAC, facecolor="white", zorder=2))
    ax.text(x + KART_W / 2, KART_Y + KART_H - 0.44, baslik, ha="center",
            va="center", fontsize=BASLIK_FS, color=MAVI, fontweight="bold",
            zorder=3)
    ax.text(x + KART_W / 2, KART_Y + 0.93, govde, ha="center", va="center",
            fontsize=GOVDE_FS, color=GRI, linespacing=1.45, zorder=3)
    ax.text(x + KART_W / 2, 0.55, risk, ha="center", va="center",
            fontsize=RISK_FS, color=LAC, style="italic", linespacing=1.35,
            zorder=3)
    if i < len(ADIMLAR) - 1:
        ax.add_patch(FancyArrowPatch((x + KART_W + 0.05, KART_Y + KART_H / 2),
                     (x + KART_W + BOSLUK - 0.05, KART_Y + KART_H / 2),
                     arrowstyle="-|>", mutation_scale=11,
                     linewidth=1.2, color=MAVI, zorder=1))

if "--kontrol" in sys.argv:
    sorun = 0
    ic = KART_W - 0.26
    for baslik, govde, risk in ADIMLAR:
        for s, fs, b in ((baslik, BASLIK_FS, True), (govde, GOVDE_FS, False),
                         (risk, RISK_FS, False)):
            for satir in s.split("\n"):
                if olc(fig, ax, satir, fs, b) > ic:
                    print("TAŞIYOR:", satir)
                    sorun += 1
    print(f"şema: {len(ADIMLAR)} kutu, {G} × {Y} cm")
    print("kontrol: " + ("TAŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-iot-akis.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
