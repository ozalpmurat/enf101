# 13. hafta: ajan uygulaması, yapay zekâ modeli, MCP köprüsü ve diğer uygulama arasındaki akış.
# Kullanım: python3 diyagram_betikleri/diagram-ajan-mcp.py [--kontrol]
# Çıktı: hafta-13-uretici-yapay-zeka/gorseller/diagram-ajan-mcp.png
# Gömülü başlık yok (AGENTS.md §8). Kompakt yatay düzen: Ajan'ın üstünde geniş Model, altında geniş Dosya kutusu; 13 cm basım genişliği.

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
ACIK_MAVI = "#B3D1EE"
GRI = "#595959"

plt.rcParams["font.family"] = "DejaVu Sans"

# Ölçüler cm cinsinden (kompakt yatay düzen: 13 × 5,8 cm)
G, Y = 13.0, 5.8
KENAR = 0.15
BOSLUK = 1.0167
GENISLIKLER = [1.90, 2.55, 2.55, 2.65]

KUTU_Y, KUTU_H = 1.875, 2.05
KUTU_UST = KUTU_Y + KUTU_H
MODEL_Y, MODEL_H = 4.65, 0.95
MODEL_UST = MODEL_Y + MODEL_H
MODEL_G = 4.60
DOSYA_Y, DOSYA_H = 0.20, 0.95
DOSYA_UST = DOSYA_Y + DOSYA_H
DOSYA_G = 4.90

BASLIK_FS = 9.4
ALT_FS = 7.2
ETIKET_FS = 7.4
IC_PAY = 0.12

KUTULAR = [
    {"baslik": ["Kullanıcı"], "alt": [], "merkez": True},
    {"baslik": ["Ajan", "uygulaması"],
     "alt": ["araçlar + izinler"]},
    {"baslik": ["MCP", "köprüsü"],
     "alt": ["Model Context Protocol / Model Bağlam Protokolü"],
     "vurgu": True},
    {"baslik": ["Diğer", "uygulama"],
     "alt": ["ör. FreeCAD, Blender, Inkscape, Shotcut, Unity, tarayıcı, dosya"],
     "vurgu": True},
]

MODEL = {"baslik": ["Model"],
         "alt": ["yapay zekâ modeli · metin üretir"]}

DOSYA = {"baslik": ["Dosya ve klasörleriniz"],
         "alt": ["ör. ders notları, PDF, hesap tablosu"]}

# (ileri etiket, geri etiket) — her biri satır listesi
OKLAR = [
    (["görev,", "onay"], ["cevap"]),
    (["araç", "çağrısı"], ["sonuç/", "çıktı"]),
    (["komut"], ["sonuç/", "çıktı"]),
]

ILERI_Y = 3.04
GERI_Y = 2.60
ILERI_ETIKET_Y = [3.58, 3.30]
GERI_ETIKET_Y = [2.35, 2.07]

# Dikey iki yönlü ok: kırmızı değil, mavi (geri dönüş yönü okun yönüyle)
DIKEY_ARALIK = 0.30  # merkezden sağa/sola ok kayması
DIKEY_ETIKET_FARK = 0.12
DIKEY_ETIKET_UST_Y = (KUTU_UST + MODEL_Y) / 2
DIKEY_ETIKET_ALT_Y = (DOSYA_UST + KUTU_Y) / 2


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
    kenar = MAVI if kutu.get("vurgu") else LAC
    zemin = ACIK_MAVI if kutu.get("vurgu") else ZEMIN
    ax.add_patch(FancyBboxPatch((x0, y0), w, h,
                 boxstyle="round,pad=0.02,rounding_size=0.10",
                 linewidth=1.4, edgecolor=kenar, facecolor=zemin, zorder=2))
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
    y_bas = ust - 0.30 - len(kutu["baslik"]) * 0.34 - 0.00
    for j, satir in enumerate(alt_satirlar):
        y = y_bas - j * 0.27
        t = ax.text(mx, y, satir, ha="center", va="center",
                    fontsize=ALT_FS, color=GRI, zorder=3)
        kayitli_metinler.append((t, izin, False))


# Yatay sıradaki dört kutu
x = KENAR
konumlar = []
for w in GENISLIKLER:
    konumlar.append((x, w))
    x += w + BOSLUK

for (x0, w), kutu in zip(konumlar, KUTULAR):
    kutu_ciz(x0, KUTU_Y, w, KUTU_H, kutu)

# Model kutusu Ajan uygulamasının üstünde, Dosya kutusu altında ortalanmış
ajan_x0, ajan_w = konumlar[1]
ajan_mx = ajan_x0 + ajan_w / 2
model_x0 = ajan_mx - MODEL_G / 2
kutu_ciz(model_x0, MODEL_Y, MODEL_G, MODEL_H, MODEL)
dosya_x0 = ajan_mx - DOSYA_G / 2
kutu_ciz(dosya_x0, DOSYA_Y, DOSYA_G, DOSYA_H, DOSYA)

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

# Ajan ↔ Model: iki yönlü dikey ok (sol: yukarı istem/bağlam, sağ: aşağı yanıt)
sol_x = ajan_mx - DIKEY_ARALIK
sag_x = ajan_mx + DIKEY_ARALIK

# yukarı: Ajan uygulaması -> Model
dikey_alt = KUTU_UST + ETIKET_BOSLUK
dikey_ust = MODEL_Y - ETIKET_BOSLUK
ax.annotate("", xy=(sol_x, dikey_ust), xytext=(sol_x, dikey_alt),
            arrowprops=ok_stili, zorder=4)
oklar.append(("dikey-ust-yukari", (sol_x, dikey_alt), (sol_x, dikey_ust)))
# aşağı: Model -> Ajan uygulaması
ax.annotate("", xy=(sag_x, dikey_alt), xytext=(sag_x, dikey_ust),
            arrowprops=ok_stili, zorder=4)
oklar.append(("dikey-ust-asagi", (sag_x, dikey_ust), (sag_x, dikey_alt)))

sol_etiket_x = sol_x - DIKEY_ETIKET_FARK
sag_etiket_x = sag_x + DIKEY_ETIKET_FARK
t = ax.text(sol_etiket_x, DIKEY_ETIKET_UST_Y, "istem, bağlam", ha="right", va="center",
            fontsize=ETIKET_FS, color=GRI, zorder=5)
kayitli_metinler.append((t, (konumlar[0][0] + konumlar[0][1], KUTU_UST,
                             sol_x - 0.05, MODEL_Y), True))
t = ax.text(sag_etiket_x, DIKEY_ETIKET_UST_Y, "yanıt (metin)", ha="left", va="center",
            fontsize=ETIKET_FS, color=GRI, zorder=5)
kayitli_metinler.append((t, (sag_x + 0.05, KUTU_UST,
                             konumlar[2][0], MODEL_Y), True))

# Ajan ↔ Dosya: iki yönlü dikey ok (sol: yukarı okur/arar, sağ: aşağı yazar)
dikey_alt_ust = KUTU_Y - ETIKET_BOSLUK
dikey_alt_alt = DOSYA_UST + ETIKET_BOSLUK
# yukarı: Dosya -> Ajan uygulaması
ax.annotate("", xy=(sol_x, dikey_alt_ust), xytext=(sol_x, dikey_alt_alt),
            arrowprops=ok_stili, zorder=4)
oklar.append(("dikey-alt-yukari", (sol_x, dikey_alt_alt), (sol_x, dikey_alt_ust)))
# aşağı: Ajan uygulaması -> Dosya
ax.annotate("", xy=(sag_x, dikey_alt_alt), xytext=(sag_x, dikey_alt_ust),
            arrowprops=ok_stili, zorder=4)
oklar.append(("dikey-alt-asagi", (sag_x, dikey_alt_ust), (sag_x, dikey_alt_alt)))

t = ax.text(sol_etiket_x, DIKEY_ETIKET_ALT_Y, "okur, arar", ha="right", va="center",
            fontsize=ETIKET_FS, color=GRI, zorder=5)
kayitli_metinler.append((t, (konumlar[0][0] + konumlar[0][1], DOSYA_UST,
                             sol_x - 0.05, KUTU_Y), True))
t = ax.text(sag_etiket_x, DIKEY_ETIKET_ALT_Y, "yazar", ha="left", va="center",
            fontsize=ETIKET_FS, color=GRI, zorder=5)
kayitli_metinler.append((t, (sag_x + 0.05, DOSYA_UST,
                             konumlar[2][0], KUTU_Y), True))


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

    # ok uzunluğu ve kutu kenarına oturma denetimi
    ASGARI_OK = 0.60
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

cikti = HEDEF / "diagram-ajan-mcp.png"
fig.savefig(cikti, dpi=200, facecolor="white")
plt.close(fig)
print(f"{cikti.relative_to(KOK)} üretildi")
