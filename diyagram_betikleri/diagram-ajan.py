# 13. hafta: ajan uygulaması, yapay zekâ modeli, kullanıcı ve dosya/klasörler arasındaki akış.
# Kullanım: python3 diyagram_betikleri/diagram-ajan.py [--kontrol]
# Çıktı: hafta-13-uretici-yapay-zeka/gorseller/diagram-ajan.png
# Gömülü başlık yok (AGENTS.md §8). Kompakt düzen: Kullanıcı solda, Ajan ortada, Dosya sağda; Model Ajan'ın üstünde.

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
ZEMIN = "#EDF2F9"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

# Ölçüler cm cinsinden (10,9 × 4,18 cm)
G, Y = 10.9, 4.18
KENAR = 0.15
BOSLUK = 0.90
GENISLIKLER = [1.85, 2.60, 4.30]

KUTU_Y, KUTU_H = 0.20, 2.05
KUTU_UST = KUTU_Y + KUTU_H
MODEL_Y, MODEL_H = 3.08, 0.95
MODEL_UST = MODEL_Y + MODEL_H

BASLIK_FS = 9.0
ALT_FS = 7.0
ETIKET_FS = 7.2
IC_PAY = 0.12

KUTULAR = [
    {"baslik": ["Kullanıcı"], "alt": [], "merkez": True},
    {"baslik": ["Ajan", "uygulaması"],
     "alt": ["araçlar + izinler"]},
    {"baslik": ["Dosya ve klasörleriniz"],
     "alt": ["ör. ders notları, PDF, hesap tablosu, program kodları"]},
]

MODEL = {"baslik": ["Model"],
         "alt": ["yapay zekâ modeli · metin üretir"]}

# (ileri etiket, geri etiket) — her biri satır listesi
OKLAR = [
    (["görev,", "onay"], ["cevap"]),
    (["okur,", "arar"], ["yazar"]),
]

ILERI_Y = KUTU_Y + 1.165
GERI_Y = KUTU_Y + 0.725
ILERI_ETIKET_Y = [ILERI_Y + 0.54, ILERI_Y + 0.26]
GERI_ETIKET_Y = [GERI_Y - 0.25]

# Dikey iki yönlü ok: merkezden sağa/sola ok kayması
DIKEY_ARALIK = 0.30
DIKEY_ETIKET_FARK = 0.12
DIKEY_ETIKET_UST_Y = (KUTU_UST + MODEL_Y) / 2


def olc(fig, ax, metin, fs, bold=False, aile=None):
    t = ax.text(0, 0, metin, fontsize=fs, fontweight="bold" if bold else "normal",
                fontfamily=aile)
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

kayitli_metinler = []  # (sanatçı, izinli dikdörtgen, etiket mi)
kutu_dikdortgenleri = []
oklar = []  # (ad, (x0, y0), (x1, y1))


def kutu_ciz(x0, y0, w, h, kutu):
    ax.add_patch(FancyBboxPatch((x0, y0), w, h,
                 boxstyle="round,pad=0.02,rounding_size=0.10",
                 linewidth=1.4, edgecolor=LAC, facecolor=ZEMIN, zorder=2))
    kutu_dikdortgenleri.append((x0, y0, x0 + w, y0 + h))
    mx = x0 + w / 2
    ust = y0 + h
    izin = (x0 + IC_PAY, y0 + IC_PAY, x0 + w - IC_PAY, ust - IC_PAY)
    if kutu.get("merkez"):
        t = ax.text(mx, y0 + h / 2, kutu["baslik"][0], ha="center", va="center",
                    fontsize=BASLIK_FS, color=LAC, fontweight="bold", zorder=3)
        kayitli_metinler.append((t, izin, False))
        return
    for j, satir in enumerate(kutu["baslik"]):
        y = ust - 0.30 - j * 0.34
        t = ax.text(mx, y, satir, ha="center", va="center",
                    fontsize=BASLIK_FS, color=LAC, fontweight="bold", zorder=3)
        kayitli_metinler.append((t, izin, False))
    alt_satirlar = []
    for parca in kutu["alt"]:
        alt_satirlar.extend(sar(fig, ax, parca, ALT_FS, w - 2 * IC_PAY))
    y_bas = ust - 0.30 - len(kutu["baslik"]) * 0.34
    for j, satir in enumerate(alt_satirlar):
        y = y_bas - j * 0.27
        t = ax.text(mx, y, satir, ha="center", va="center",
                    fontsize=ALT_FS, color=GRI, zorder=3)
        kayitli_metinler.append((t, izin, False))


# Yatay sıradaki üç kutu
x = KENAR
konumlar = []
for w in GENISLIKLER:
    konumlar.append((x, w))
    x += w + BOSLUK

for (x0, w), kutu in zip(konumlar, KUTULAR):
    kutu_ciz(x0, KUTU_Y, w, KUTU_H, kutu)

# Model kutusu Ajan uygulamasının üstünde ortalanmış
ajan_x0, ajan_w = konumlar[1]
ajan_mx = ajan_x0 + ajan_w / 2
model_x0 = ajan_mx - 4.6 / 2
kutu_ciz(model_x0, MODEL_Y, 4.6, MODEL_H, MODEL)

ok_stili = dict(arrowstyle="-|>", color=MAVI, lw=1.35,
                shrinkA=0, shrinkB=0, mutation_scale=10)
ETIKET_BOSLUK = 0.02

for i, (ileri, geri) in enumerate(OKLAR):
    gap_sol = konumlar[i][0] + konumlar[i][1]
    gap_sag = konumlar[i + 1][0]
    mx = (gap_sol + gap_sag) / 2
    bas = gap_sol + ETIKET_BOSLUK
    son = gap_sag - ETIKET_BOSLUK
    # ileri ok (soldan sağa)
    ax.annotate("", xy=(son, ILERI_Y), xytext=(bas, ILERI_Y),
                arrowprops=ok_stili, zorder=4)
    oklar.append((f"yatay-ileri-{i + 1}", (bas, ILERI_Y), (son, ILERI_Y)))
    # geri ok (sağdan sola)
    ax.annotate("", xy=(bas, GERI_Y), xytext=(son, GERI_Y),
                arrowprops=ok_stili, zorder=4)
    oklar.append((f"yatay-geri-{i + 1}", (son, GERI_Y), (bas, GERI_Y)))
    for j, satir in enumerate(ileri):
        t = ax.text(mx, ILERI_ETIKET_Y[j], satir, ha="center", va="center",
                    fontsize=ETIKET_FS, color=GRI, zorder=5)
        kayitli_metinler.append((t, (gap_sol + 0.03, ILERI_Y + 0.05,
                                     gap_sag - 0.03, KUTU_UST), True))
    for j, satir in enumerate(geri):
        t = ax.text(mx, GERI_ETIKET_Y[j], satir, ha="center", va="center",
                    fontsize=ETIKET_FS, color=GRI, zorder=5)
        kayitli_metinler.append((t, (gap_sol + 0.03, KUTU_Y,
                                     gap_sag - 0.03, GERI_Y - 0.05), True))

# Ajan ↔ Model: iki yönlü dikey ok (sol: yukarı istek/bağlam, sağ: aşağı yanıt)
sol_x = ajan_mx - DIKEY_ARALIK
sag_x = ajan_mx + DIKEY_ARALIK

dikey_alt = KUTU_UST + ETIKET_BOSLUK
dikey_ust = MODEL_Y - ETIKET_BOSLUK
ax.annotate("", xy=(sol_x, dikey_ust), xytext=(sol_x, dikey_alt),
            arrowprops=ok_stili, zorder=4)
oklar.append(("dikey-ust-yukari", (sol_x, dikey_alt), (sol_x, dikey_ust)))
ax.annotate("", xy=(sag_x, dikey_alt), xytext=(sag_x, dikey_ust),
            arrowprops=ok_stili, zorder=4)
oklar.append(("dikey-ust-asagi", (sag_x, dikey_ust), (sag_x, dikey_alt)))

sol_etiket_x = sol_x - DIKEY_ETIKET_FARK
sag_etiket_x = sag_x + DIKEY_ETIKET_FARK
t = ax.text(sol_etiket_x, DIKEY_ETIKET_UST_Y, "istem, bağlam", ha="right", va="center",
            fontsize=ETIKET_FS, color=GRI, zorder=5)
kayitli_metinler.append((t, (KENAR, KUTU_UST, sol_x - 0.05, MODEL_Y), True))
t = ax.text(sag_etiket_x, DIKEY_ETIKET_UST_Y, "yanıt (metin)", ha="left", va="center",
            fontsize=ETIKET_FS, color=GRI, zorder=5)
kayitli_metinler.append((t, (sag_x + 0.05, KUTU_UST, G - KENAR, MODEL_Y), True))


if "--kontrol" in sys.argv:
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    inv = ax.transData.inverted()
    sorun = 0
    kutular = []
    for t, izin, etiket in kayitli_metinler:
        bb = t.get_window_extent(renderer=renderer)
        (x0, y0), (x1, y1) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
        kutular.append((t.get_text(), x0, y0, x1, y1, etiket))
        ix0, iy0, ix1, iy1 = izin
        if x0 < ix0 - 1e-6 or x1 > ix1 + 1e-6 or y0 < iy0 - 1e-6 or y1 > iy1 + 1e-6:
            print(f"TAŞIYOR: {t.get_text()!r} izin alanının dışında")
            sorun += 1

    # metin–metin çakışması (her çift bir kez)
    for i in range(len(kutular)):
        m1, x0, y0, x1, y1, _ = kutular[i]
        for j in range(i + 1, len(kutular)):
            m2, ax0, ay0, ax1, ay1, _ = kutular[j]
            if not (x1 <= ax0 or x0 >= ax1 or y1 <= ay0 or y0 >= ay1):
                print(f"ÇAKIŞMA (metin–metin): {m1!r} ile {m2!r}")
                sorun += 1

    # etiket–kutu ve etiket–ok çakışması
    ok_pay = 0.04
    for metin, x0, y0, x1, y1, etiket in kutular:
        if not etiket:
            continue
        for kx0, ky0, kx1, ky1 in kutu_dikdortgenleri:
            if not (x1 <= kx0 or x0 >= kx1 or y1 <= ky0 or y0 >= ky1):
                print(f"ÇAKIŞMA (ok etiketi–kutu): {metin!r}")
                sorun += 1
        for ad, (ox0, oy0), (ox1, oy1) in oklar:
            ax0, ax1 = min(ox0, ox1) - ok_pay, max(ox0, ox1) + ok_pay
            ay0, ay1 = min(oy0, oy1) - ok_pay, max(oy0, oy1) + ok_pay
            if not (x1 <= ax0 or x0 >= ax1 or y1 <= ay0 or y0 >= ay1):
                print(f"ÇAKIŞMA (ok etiketi–ok {ad}): {metin!r}")
                sorun += 1

    # ok uzunluğu denetimi
    ASGARI_OK = 0.50
    for ad, (ox0, oy0), (ox1, oy1) in oklar:
        uzunluk = ((ox1 - ox0) ** 2 + (oy1 - oy0) ** 2) ** 0.5
        if uzunluk < ASGARI_OK:
            print(f"KISA OK: {ad} ({uzunluk:.2f} cm < {ASGARI_OK:.2f} cm)")
            sorun += 1
    print("ok uzunlukları (cm): " + ", ".join(
        f"{ad}={((ox1 - ox0) ** 2 + (oy1 - oy0) ** 2) ** 0.5:.2f}"
        for ad, (ox0, oy0), (ox1, oy1) in oklar))
    print("kontrol: " + ("TAŞMA/ÇAKIŞMA VAR" if sorun else "temiz"))
    raise SystemExit(1 if sorun else 0)

cikti = HEDEF / "diagram-ajan.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
