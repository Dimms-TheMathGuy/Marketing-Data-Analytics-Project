"""Pembangun notebooks/08_cost_benefit.ipynb (Bab 3.3)."""
import nbformat as nbf

nb = nbf.v4.new_notebook()
C = []

C.append(nbf.v4.new_markdown_cell("""# 08 — Cost–Benefit: BOM, Unit Economics, Break-even, ROI (Bab 3.3)

Input dari notebook sebelumnya:
- **Harga jual**: Rp700.000 (notebook 07 — titik harga wajar Van Westendorp segmen komuter kantoran)
- **Spesifikasi**: mesh berventilasi + insole anti-bau lepas-pasang + outsole beruji abrasi (notebook 07)
- **Segmen target**: komuter kantoran (notebook 06)

**Status angka di notebook ini: ILUSTRATIF.** Struktur biaya mengacu research notes Ide 4
(biaya pabrik sneaker buatan Indonesia ±Rp180–280 rb; cadangan garansi 0,6–1,5% harga; cetakan
US$2.000–8.000 per lebar) dan asumsi yang ditandai eksplisit. Semua harus divalidasi dengan
penawaran OEM dalam rupiah sebelum dipakai untuk keputusan nyata."""))

C.append(nbf.v4.new_code_cell("""from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd()
FIG = ROOT / "figures"; FIG.mkdir(exist_ok=True)
RES = ROOT / "data" / "results"; RES.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"figure.dpi": 110, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.alpha": .25, "font.size": 10})

def rupiah(x):
    return f"Rp{x:,.0f}".replace(",", ".")

HARGA = 700_000  # dari notebooks/07_pricing_material.ipynb
pricing = json.load(open(RES / "07_pricing.json"))
print("Harga dari notebook 07:", rupiah(pricing["harga_rekomendasi_rp"]))"""))

C.append(nbf.v4.new_markdown_cell("""## 1. Bill of Materials (BOM) per pasang

Rincian mengikuti spesifikasi notebook 07. Total harus jatuh di rentang referensi research notes
(Rp180–280 rb per pasang untuk sneaker buatan Indonesia) — kalau tidak, spesifikasi diturunkan."""))

C.append(nbf.v4.new_code_cell("""bom = pd.Series({  # ASUMSI per komponen, wajib divalidasi penawaran OEM
    "Upper engineered mesh berventilasi": 45_000,
    "Midsole EVA + strobel berlubang": 40_000,
    "Outsole karet tahan abrasi": 30_000,
    "Insole spacer anti-bau (lepas-pasang)": 25_000,
    "Lining tipis + tali + aksesori": 15_000,
    "Lem & bahan kimia": 15_000,
    "Tenaga kerja perakitan": 35_000,
    "Kemasan": 15_000,
    "Overhead pabrik": 25_000,
})
COGS = int(bom.sum())
tab = pd.DataFrame({"Rp": bom, "% COGS": (bom / COGS * 100).round(1)})
print(tab.to_string())
print(f"\\nTotal COGS/pasang: {rupiah(COGS)} | rentang referensi Rp180–280rb:",
      180_000 <= COGS <= 280_000)"""))

C.append(nbf.v4.new_markdown_cell("""## 2. Unit economics per pasang (kanal marketplace)

Kanal utama: marketplace (53% pembelian terakhir responden, notebook 04). Biaya variabel:
komisi + biaya layanan marketplace (asumsi 8%), subsidi ongkir rata-rata (asumsi Rp15 rb/pasang),
cadangan garansi 1% harga (rentang referensi 0,6–1,5% dari model research notes Ide 1)."""))

C.append(nbf.v4.new_code_cell("""unit = pd.Series({
    "Harga jual": HARGA,
    "COGS (BOM)": -COGS,
    "Komisi+layanan marketplace (8%)": -round(.08 * HARGA),
    "Subsidi ongkir rata-rata": -15_000,
    "Cadangan garansi (1% harga)": -round(.01 * HARGA),
})
KONTRIBUSI = int(unit.sum())
unit["KONTRIBUSI per pasang (sebelum marketing)"] = KONTRIBUSI
print(unit.map(rupiah).to_string())
print(f"\\nMargin kontribusi: {KONTRIBUSI / HARGA * 100:.1f}% harga")
print(f"Rasio harga/COGS: {HARGA / COGS:.2f}x (rentang referensi DTC 2,5–3,5x)")"""))

C.append(nbf.v4.new_markdown_cell("""## 3. Biaya tetap tahun pertama & break-even

Biaya tetap (asumsi, lean): cetakan/last 1 lebar (referensi US$2–8 rb → Rp50 jt), uji lab +
sertifikasi (Rp20 jt), desain & branding awal (Rp40 jt), legal + merek DJKI (Rp10 jt).
Tim lean (Rp15 jt/bulan) dihitung sebagai opex, bukan biaya tetap proyek, supaya break-even
dibaca per unit terjual."""))

C.append(nbf.v4.new_code_cell("""fixed = pd.Series({
    "Cetakan & last (1 lebar)": 50_000_000,
    "Uji lab & sertifikasi (abrasi, lem, ventilasi)": 20_000_000,
    "Desain & branding awal": 40_000_000,
    "Legal, PT, merek DJKI": 10_000_000,
})
FIXED = int(fixed.sum())
OPEX_BLN = 15_000_000
print(fixed.map(rupiah).to_string())
print(f"\\nTotal biaya tetap proyek: {rupiah(FIXED)} | Opex tim: {rupiah(OPEX_BLN)}/bulan")

be_units_proyek = FIXED / KONTRIBUSI
print(f"\\nBreak-even biaya tetap proyek: {be_units_proyek:,.0f} pasang")
be_units_bln = OPEX_BLN / KONTRIBUSI
print(f"Break-even opex bulanan: {be_units_bln:,.0f} pasang/bulan")"""))

C.append(nbf.v4.new_markdown_cell("""## 4. Skenario tahun pertama: pesimis / dasar / optimis

Volume bulanan adalah ASUMSI skenario (bukan proyeksi). Marketing = 20% pendapatan (asumsi).
Yang dilaporkan: pendapatan, laba operasi bulanan, total tahun 1 setelah biaya tetap, dan ROI atas
modal awal (biaya tetap + inventaris awal 500 pasang — asumsi MOQ)."""))

C.append(nbf.v4.new_code_cell("""INV_AWAL = 500 * COGS  # inventaris awal 500 pasang (asumsi MOQ)
MODAL = FIXED + INV_AWAL
MKT = 0.20  # marketing sebagai share pendapatan

rows = {}
for nama, vol in [("Pesimis", 150), ("Dasar", 400), ("Optimis", 800)]:
    rev_bln = vol * HARGA
    laba_bln = vol * KONTRIBUSI - MKT * rev_bln - OPEX_BLN
    tahun1 = 12 * laba_bln - FIXED
    roi = tahun1 / MODAL
    rows[nama] = {"pasang/bulan": vol, "pendapatan/bulan": rev_bln, "laba_operasi/bulan": laba_bln,
                  "laba tahun 1 (stlh biaya tetap)": tahun1, "ROI tahun 1": roi}
sk = pd.DataFrame(rows).T
fmt = sk.copy()
for c in ["pendapatan/bulan", "laba_operasi/bulan", "laba tahun 1 (stlh biaya tetap)"]:
    fmt[c] = fmt[c].map(rupiah)
fmt["ROI tahun 1"] = (sk["ROI tahun 1"] * 100).round(0).astype(int).astype(str) + "%"
print(f"Modal awal (biaya tetap + inventaris 500 pasang): {rupiah(MODAL)}\\n")
print(fmt.to_string())"""))

C.append(nbf.v4.new_code_cell("""fig, ax = plt.subplots(figsize=(8, 4.8))
vol = np.arange(0, 1000, 10)
for nama, mkt, col in [("Tanpa marketing", 0, "#9ca3af"), ("Marketing 20% pendapatan", MKT, "#2563eb")]:
    laba = vol * KONTRIBUSI - mkt * vol * HARGA - OPEX_BLN
    ax.plot(vol, laba / 1e6, label=f"{nama} (BE={ (OPEX_BLN / (KONTRIBUSI - mkt * HARGA)):,.0f} ps/bln)", color=col)
ax.axhline(0, color="black", lw=.8)
for nama, v in [("Pesimis", 150), ("Dasar", 400), ("Optimis", 800)]:
    ax.axvline(v, ls=":", lw=1)
    ax.annotate(nama, (v, ax.get_ylim()[1] * .9), fontsize=8, ha="center")
ax.set_xlabel("Pasang terjual per bulan"); ax.set_ylabel("Laba operasi (Rp juta/bulan)")
ax.set_title("Break-even operasional bulanan")
ax.legend(frameon=False, fontsize=9)
fig.tight_layout(); fig.savefig(FIG / "08_breakeven.png", dpi=150, bbox_inches="tight")"""))

C.append(nbf.v4.new_markdown_cell("""## 5. Sensitivitas: skenario dasar diganggu

Empat gangguan pada skenario dasar (400 pasang/bulan): COGS +20%, harga −10%, komisi marketplace
naik ke 12%, dan volume turun 25%."""))

C.append(nbf.v4.new_code_cell("""def laba_dasar(harga=HARGA, cogs=COGS, komisi=.08, vol=400, mkt=MKT):
    kontrib = harga - cogs - komisi * harga - 15_000 - .01 * harga
    return vol * kontrib - mkt * vol * harga - OPEX_BLN

sens = pd.Series({
    "Dasar": laba_dasar(),
    "COGS +20%": laba_dasar(cogs=int(COGS * 1.2)),
    "Harga -10%": laba_dasar(harga=int(HARGA * .9)),
    "Komisi 12%": laba_dasar(komisi=.12),
    "Volume -25%": laba_dasar(vol=300),
})
print(sens.map(rupiah).to_string())
print(f"\\nTetap laba di semua gangguan? {(sens > 0).all()}")"""))

C.append(nbf.v4.new_code_cell("""out = {
    "harga_jual_rp": HARGA,
    "bom_per_komponen_rp": {k: int(v) for k, v in bom.items()},
    "cogs_rp": COGS,
    "biaya_variabel": {"komisi_marketplace_pct": 8, "subsidi_ongkir_rp": 15_000, "cadangan_garansi_pct": 1},
    "kontribusi_per_pasang_rp": KONTRIBUSI,
    "margin_kontribusi_pct": round(KONTRIBUSI / HARGA * 100, 1),
    "rasio_harga_cogs": round(HARGA / COGS, 2),
    "biaya_tetap_proyek_rp": {k: int(v) for k, v in fixed.items()},
    "total_biaya_tetap_rp": FIXED,
    "opex_bulanan_rp": OPEX_BLN,
    "modal_awal_rp": int(MODAL),
    "breakeven": {"biaya_tetap_pasang": round(be_units_proyek), "opex_bulanan_pasang": round(be_units_bln),
                   "dengan_marketing_20pct_pasang_bln": round(OPEX_BLN / (KONTRIBUSI - MKT * HARGA))},
    "skenario_tahun1": {nama: {"pasang_bulan": int(r["pasang/bulan"]),
                               "laba_operasi_bulan_rp": int(r["laba_operasi/bulan"]),
                               "laba_tahun1_rp": int(r["laba tahun 1 (stlh biaya tetap)"]),
                               "roi_tahun1_pct": round(float(r["ROI tahun 1"]) * 100)}
                        for nama, r in sk.iterrows()},
    "sensitivitas_laba_bulanan_rp": {k: int(v) for k, v in sens.items()},
    "status": "ILUSTRATIF — BOM, komisi, volume, marketing adalah asumsi; validasi wajib: penawaran OEM, tarif resmi marketplace, uji lab",
}
with open(RES / "08_costbenefit.json", "w") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
print("tersimpan:", RES / "08_costbenefit.json")"""))

C.append(nbf.v4.new_markdown_cell("""## 6. Kesimpulan untuk Bab 3.3

1. **BOM masuk rentang referensi.** Total COGS per pasang jatuh di dalam rentang research notes
   (Rp180–280 rb) dengan spesifikasi ventilasi + anti-bau penuh — spesifikasi tidak perlu diturunkan.
2. **Unit economics sehat di atas kertas.** Margin kontribusi ~50% harga, rasio harga/COGS di dalam
   rentang DTC 2,5–3,5×. Break-even opex bulanan hanya puluhan pasang/bulan; break-even seluruh
   biaya tetap proyek beberapa ratus pasang.
3. **Skenario dasar menguntungkan tahun pertama**, dan tetap laba di keempat gangguan sensitivitas.
   Titik kritisnya bukan margin, melainkan **volume**: di bawah ~200 pasang/bulan proyek tidak
   mengembalikan modal dalam tahun pertama.
4. **Yang wajib divalidasi sebelum Bab III difinalkan:** penawaran OEM rupiah nyata, tarif resmi
   marketplace saat peluncuran, biaya uji lab sesungguhnya, dan asumsi volume lewat pre-order atau
   survei riil. Angka di notebook ini ilustratif dan sengaja dibuat konservatif."""))

nb["cells"] = C
nbf.write(nb, "notebooks/08_cost_benefit.ipynb")
print("written notebooks/08_cost_benefit.ipynb,", len(C), "cells")
