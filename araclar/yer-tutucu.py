#!/usr/bin/env python3
"""Görünür bir "yer tutucu" (placeholder) görsel üretir.

Kullanım (depo kökünde):
    python3 araclar/yer-tutucu.py \
        --ad hafta-13-uretici-yapay-zeka/gorseller/ekran-sohbet-istem.png \
        --aciklama "Sohbet penceresinde güçlü istem ve cevabı aynı karede" \
        --olcu 1200x800

Üretilen görsel açık zeminli, kesikli çerçeveli bir kutudur; ortasında
"YER TUTUCU" başlığı, ne çekileceğini anlatan kısa açıklama, dosya adı ve
hedef ölçü yazar. Amaç, henüz çekilmemiş bir ekran görüntüsünün yerini
belgede görünür biçimde tutmaktır. Gerçek görüntü aynı adla üzerine yazılır.

--ad      : çıktı dosyasının yolu (depo köküne göre; .png)
--aciklama: ne çekileceğinin kısa açıklaması
--olcu    : hedef piksel ölçüsü, GENISLIKxYUKSEKLIK (ör. 1200x800)
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

KOK = Path(__file__).resolve().parent.parent

LAC = "#1F3864"
MAVI = "#2E74B5"
ZEMIN = "#EDF2F9"
GRI = "#595959"

DPI = 100  # 1 inç = 100 piksel; figsize doğrudan piksel ölçüsünü verir


def olcu_coz(deger: str) -> tuple[int, int]:
    try:
        g, y = deger.lower().replace("×", "x").split("x")
        g, y = int(g), int(y)
    except ValueError as hata:
        raise SystemExit(f"HATA: --olcu GENISLIKxYUKSEKLIK olmalı (verilen: {deger})") from hata
    if g < 300 or y < 200:
        raise SystemExit("HATA: ölçü en az 300x200 olmalı")
    return g, y


def main() -> None:
    ap = argparse.ArgumentParser(description="Görünür yer tutucu PNG üretir.")
    ap.add_argument("--ad", required=True, help="üretilecek PNG yolu")
    ap.add_argument("--aciklama", required=True, help="ne çekileceğinin kısa açıklaması")
    ap.add_argument("--olcu", required=True, help="GENISLIKxYUKSEKLIK, ör. 1200x800")
    args = ap.parse_args()

    gpx, ypx = olcu_coz(args.olcu)
    cikti = Path(args.ad)
    if not cikti.is_absolute():
        cikti = KOK / cikti
    cikti.parent.mkdir(parents=True, exist_ok=True)

    fig = plt.figure(figsize=(gpx / DPI, ypx / DPI), dpi=DPI)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, gpx)
    ax.set_ylim(0, ypx)
    ax.axis("off")
    ax.add_patch(Rectangle((0, 0), gpx, ypx, facecolor=ZEMIN, edgecolor="none", zorder=0))

    # kesikli çerçeve
    pay = 0.05 * min(gpx, ypx)
    ax.add_patch(Rectangle((pay, pay), gpx - 2 * pay, ypx - 2 * pay,
                 facecolor="none", edgecolor=MAVI, linewidth=2.4,
                 linestyle=(0, (7, 5)), zorder=1))

    # başlık
    ax.text(gpx / 2, ypx * 0.70, "YER TUTUCU", ha="center", va="center",
            fontsize=0.052 * ypx, color=LAC, fontweight="bold", zorder=2)

    # açıklama: ölçülerek sarılır (en fazla kutunun %80'i)
    def genislik(metin: str, fs: float) -> float:
        t = ax.text(0, 0, metin, fontsize=fs)
        fig.canvas.draw()
        bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
        inv = ax.transData.inverted()
        (x0, _), (x1, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
        t.remove()
        return x1 - x0

    fs = 0.030 * ypx
    azami = gpx * 0.80
    kelimeler, satirlar, satir = args.aciklama.split(), [], ""
    for k in kelimeler:
        deneme = (satir + " " + k).strip()
        if satir and genislik(deneme, fs) > azami:
            satirlar.append(satir)
            satir = k
        else:
            satir = deneme
    if satir:
        satirlar.append(satir)

    for i, s in enumerate(satirlar):
        ax.text(gpx / 2, ypx * 0.55 - i * fs * 1.5, s, ha="center",
                va="center", fontsize=fs, color=GRI, zorder=2)

    # dosya adı ve ölçü
    alt = ypx * 0.20
    ax.text(gpx / 2, alt + 0.045 * ypx, cikti.name, ha="center", va="center",
            fontsize=0.024 * ypx, color=LAC, fontweight="bold", zorder=2)
    ax.text(gpx / 2, alt, f"hedef ölçü: {gpx} × {ypx} piksel", ha="center",
            va="center", fontsize=0.021 * ypx, color=GRI, zorder=2)
    ax.text(gpx / 2, alt - 0.05 * ypx,
            "Gerçek görüntü bu dosyanın üzerine aynı adla yazılacak.",
            ha="center", va="center", fontsize=0.019 * ypx, color=GRI,
            style="italic", zorder=2)

    fig.savefig(cikti, dpi=DPI, facecolor=ZEMIN)
    plt.close(fig)
    print(f"{cikti.relative_to(KOK)} üretildi ({gpx} × {ypx})")


if __name__ == "__main__":
    main()
