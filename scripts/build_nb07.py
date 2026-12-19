"""Pembangun notebooks/07_pricing_material.ipynb (Bab 3.1-3.2)."""
import nbformat as nbf

nb = nbf.v4.new_notebook()
C = []

C.append(nbf.v4.new_markdown_cell("""# 07 — Harga ↔ Material: Rentang Harga dan Spesifikasi (Bab 3.1–3.2)

Sesuai PLAN bagian 4, harga dan material diputuskan bolak-balik, bukan berurutan:
1. **Tangga harga pasar** (D2, dibobot penjualan yang tersedia)
2. **Regresi hedonik**: premi rupiah tiap material/fitur
3. **Permintaan per fitur**: WTP survei (D4) + prioritas IPA (notebook 03) + sinyal penjualan
4. **Van Westendorp** pada segmen target → rentang harga yang dapat diterima
5. **Keputusan**: kalau sinyal fitur lebih kuat → material jadi patokan, harga = biaya + premi, dicek
   masuk rentang Van Westendorp; kalau sinyal harga lebih kuat → harga jadi patokan, material dipilih
   yang muat di COGS target.

Segmen target mengikuti konsep brand (Bab 2.2): **komuter kantoran** — divalidasi di notebook 06
(arketipe Premium didominasi persona ini, rentang VW-nya tertinggi)."""))

C.append(nbf.v4.new_code_cell("""from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import statsmodels.formula.api as smf

ROOT = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd()
FIG = ROOT / "figures"; FIG.mkdir(exist_ok=True)
RES = ROOT / "data" / "results"; RES.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"figure.dpi": 110, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.alpha": .25, "font.size": 10})

def rupiah(x):
    return f"Rp{x:,.0f}".replace(",", ".")

d2 = pd.read_csv(ROOT / "data/processed/catalog.csv")
d4 = pd.read_csv(ROOT / "data/processed/survey_synthetic.csv")
needs = json.load(open(RES / "03_needs.json"))
seg = json.load(open(RES / "06_segments.json"))
print(d2.shape, d4.shape)"""))

C.append(nbf.v4.new_markdown_cell("""## 1. Tangga harga pasar, dibobot penjualan

Jumlah terjual hanya tersedia untuk Ardiles (hasil scraping). Untuk brand lain, jumlah listing dipakai
sebagai proksi penawaran — keterbatasan ini diakui dan ditandai."""))

C.append(nbf.v4.new_code_cell("""tier_order = ["<300rb", "300-500rb", "500-750rb", "750rb-1jt", "1-1,5jt", "1,5-2jt", "2-3jt", ">3jt"]
penawaran = d2.price_tier.value_counts().reindex(tier_order)
ard = d2[d2.brand == "Ardiles"]
terjual_ard = ard.groupby("price_tier").sold.sum().reindex(tier_order).fillna(0)
tangga = pd.DataFrame({"listing_semua_brand": penawaran, "terjual_ardiles": terjual_ard.astype(int)})
tangga["share_terjual_ardiles"] = (tangga.terjual_ardiles / tangga.terjual_ardiles.sum()).round(3)
tangga"""))

C.append(nbf.v4.new_code_cell("""med = d2.groupby("brand").price.median().sort_values()
print("Median harga per brand:")
print(med.map(rupiah).to_string())
print("\\nKomuter kantoran VW (notebook 04): Rp525.000–912.500 | pita padat: 500rb-1jt =",
      int(penawaran.loc[["500-750rb", "750rb-1jt"]].sum()), "listing")"""))

C.append(nbf.v4.new_markdown_cell("""## 2. Regresi hedonik: berapa premi rupiah tiap fitur?

Model: `log(harga) ~ fitur + brand`, **hanya pada 397 listing dengan fitur dari deskripsi asli**
(910 Nineten, Ardiles, Reebok). Fitur Nike/adidas di notebook ini dikecualikan karena imputasi
aturan lini produk — memasukkannya akan memperkirakan "premi" dari asumsi kita sendiri.

Koefisien dibaca sebagai premi % terhadap harga dasar, mengendalikan brand."""))

C.append(nbf.v4.new_code_cell("""feat = ["upper_mesh", "breathable", "lightweight", "cushioning", "foam_premium", "durable_outsole"]
sub = d2[d2.feature_source == "deskripsi produk"].copy()
sub["log_price"] = np.log(sub.price)
m = smf.ols("log_price ~ " + " + ".join(feat) + " + C(brand)", data=sub).fit()
premi = pd.DataFrame({"koef": m.params, "p": m.pvalues,
                      "ci_lo": m.conf_int()[0], "ci_hi": m.conf_int()[1]}).drop("Intercept")
premi["premi_pct"] = (np.exp(premi.koef) - 1) * 100
print(f"R2 = {m.rsquared:.3f}, n = {int(m.nobs)}")
premi.round(3)"""))

C.append(nbf.v4.new_code_cell("""fig, ax = plt.subplots(figsize=(7.5, 4.5))
only_feat = premi.loc[[f for f in feat if f in premi.index]].sort_values("premi_pct")
colors = ["#2563eb" if p < .05 else "#9ca3af" for p in only_feat.p]
ax.barh(only_feat.index, only_feat.premi_pct, color=colors)
ax.axvline(0, color="black", lw=.8)
ax.set_xlabel("Premi harga (%, mengendalikan brand)")
ax.set_title("Premi hedonik per fitur — hanya listing berfitur asli (n=397)\\nBiru = signifikan (p<0,05)")
fig.tight_layout(); fig.savefig(FIG / "07_hedonic.png", dpi=150, bbox_inches="tight")"""))

C.append(nbf.v4.new_markdown_cell("""## 3. Permintaan per fitur: WTP, prioritas IPA, dan sinyal penjualan

Tiga sumber: (a) WTP tambahan per fitur dari survei D4 (median, dalam rupiah), (b) gap IPA dari
notebook 03, (c) untuk Ardiles: share unit terjual per fitur dibanding share listing — kalau share
terjual > share listing, fitur itu "menarik" penjualan."""))

C.append(nbf.v4.new_code_cell("""wtp_map = {"wtp_anti_odor_insole": "Insole anti-bau", "wtp_breathable_mesh": "Mesh breathable",
           "wtp_foam_premium": "Foam premium", "wtp_office_look_design": "Desain rapi kantor",
           "wtp_water_resistant": "Tahan air", "wtp_carbon_plate": "Plat karbon"}
wtp_all = d4[list(wtp_map)].median().rename(wtp_map)
target = d4[d4.latent_persona == "komuter_kantoran"]
wtp_tgt = target[list(wtp_map)].median().rename(wtp_map)
wtp = pd.DataFrame({"WTP_median_semua": wtp_all, "WTP_median_komuter": wtp_tgt}).astype(int)
wtp.sort_values("WTP_median_komuter", ascending=False)"""))

C.append(nbf.v4.new_code_cell("""ard_f = ard[ard.feature_source == "deskripsi produk"]
sinyal = pd.DataFrame({
    "share_listing": ard_f[feat].mean(),
    "share_terjual": ard_f[feat].multiply(ard_f.sold, axis=0).sum() / ard_f.sold.sum(),
}).dropna()
sinyal["lift"] = (sinyal.share_terjual / sinyal.share_listing).round(2)
sinyal.round(3)"""))

C.append(nbf.v4.new_code_cell("""fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
w = wtp.sort_values("WTP_median_komuter")
axes[0].barh(w.index, w.WTP_median_komuter / 1000, color="#2563eb")
axes[0].set_xlabel("WTP tambahan, median (Rp ribu)")
axes[0].set_title("WTP per fitur — komuter kantoran (D4)")
s = sinyal.sort_values("lift")
axes[1].barh(s.index, s.lift, color="#f59e0b")
axes[1].axvline(1, color="black", lw=.8, ls="--")
axes[1].set_xlabel("Lift: share terjual / share listing (Ardiles)")
axes[1].set_title("Fitur yang menarik penjualan (D2)")
fig.tight_layout(); fig.savefig(FIG / "07_wtp.png", dpi=150, bbox_inches="tight")"""))

C.append(nbf.v4.new_markdown_cell("""## 4. Van Westendorp: rentang harga yang dapat diterima segmen target

Empat kurva kumulatif standar dari 4 pertanyaan harga. Titik-titiknya:
- **PMC** (point of marginal cheapness): perpotongan "terlalu murah" dan "mahal" — batas bawah
- **PME** (point of marginal expensiveness): perpotongan "murah" dan "terlalu mahal" — batas atas
- **OPP** (optimal price point): perpotongan "terlalu murah" dan "terlalu mahal"
- **IDP** (indifference price): perpotongan "murah" dan "mahal" — harga yang "terasa wajar\""""))

C.append(nbf.v4.new_code_cell("""def van_westendorp(d):
    grid = np.arange(100_000, 2_500_001, 5_000)
    tc = np.array([(d.vw_too_cheap >= p).mean() for p in grid])   # reverse CDF
    ch = np.array([(d.vw_cheap >= p).mean() for p in grid])       # reverse CDF
    ex = np.array([(d.vw_expensive <= p).mean() for p in grid])   # CDF
    te = np.array([(d.vw_too_expensive <= p).mean() for p in grid])  # CDF
    def cross(a, b):
        i = np.argmin(np.abs(a - b))
        return grid[i]
    return dict(grid=grid, tc=tc, ch=ch, ex=ex, te=te,
                PMC=cross(tc, ex), PME=cross(ch, te), OPP=cross(tc, te), IDP=cross(ch, ex))

vw_target = van_westendorp(target)
vw_all = van_westendorp(d4)
hasil_vw = pd.DataFrame({"komuter_kantoran": {k: vw_target[k] for k in ["PMC", "PME", "OPP", "IDP"]},
                         "semua_responden": {k: vw_all[k] for k in ["PMC", "PME", "OPP", "IDP"]}})
print(hasil_vw.map(rupiah).to_string())
print(f"\\nRentang dapat diterima komuter kantoran: {rupiah(vw_target['PMC'])} s.d. {rupiah(vw_target['PME'])}")"""))

C.append(nbf.v4.new_code_cell("""fig, ax = plt.subplots(figsize=(8, 5))
g = vw_target["grid"] / 1000
ax.plot(g, vw_target["tc"], label="terlalu murah", color="#dc2626")
ax.plot(g, vw_target["ch"], label="murah", color="#f59e0b")
ax.plot(g, vw_target["ex"], label="mahal", color="#2563eb")
ax.plot(g, vw_target["te"], label="terlalu mahal", color="#7c3aed")
for k, c in [("OPP", "black"), ("IDP", "grey"), ("PMC", "#dc2626"), ("PME", "#7c3aed")]:
    ax.axvline(vw_target[k] / 1000, color=c, ls=":", lw=1)
    ax.annotate(f"{k}\\n{rupiah(vw_target[k])}", (vw_target[k] / 1000, .03), fontsize=8, ha="center")
ax.set_xlabel("Harga (Rp ribu)"); ax.set_ylabel("Proporsi kumulatif")
ax.set_title("Van Westendorp — komuter kantoran (n=%d)" % len(target))
ax.legend(frameon=False)
fig.tight_layout(); fig.savefig(FIG / "07_vw.png", dpi=150, bbox_inches="tight")"""))

C.append(nbf.v4.new_markdown_cell("""## 5. Keputusan: material dulu atau harga dulu?

PLAN bagian 4 langkah 5: bandingkan kekuatan sinyal."""))

C.append(nbf.v4.new_code_cell("""bukti_fitur = {
    "Gap IPA anti-bau (notebook 03)": "1,34 — terbesar dari 10 atribut, p<0,001",
    "Penawaran anti-bau di pasar (D2)": "0 dari 769 listing",
    "WTP insole anti-bau, komuter": rupiah(wtp.loc["Insole anti-bau", "WTP_median_komuter"]),
    "WTP mesh breathable, komuter": rupiah(wtp.loc["Mesh breathable", "WTP_median_komuter"]),
    "Lift terjual cushioning (Ardiles)": sinyal.loc["cushioning", "lift"] if "cushioning" in sinyal.index else "n/a",
}
bukti_harga = {
    "Pita VW komuter kantoran": f"{rupiah(vw_target['PMC'])}–{rupiah(vw_target['PME'])}",
    "Listing di pita 500rb-1jt": f"{int(penawaran.loc[['500-750rb','750rb-1jt']].sum())} dari 769 (padat)",
    "Kesimpulan notebook 04": "masuk pita ini harus dengan diferensiasi fitur, bukan perang harga",
}
print("SINYAL FITUR:"); [print(f"  - {k}: {v}") for k, v in bukti_fitur.items()]
print("SINYAL HARGA:"); [print(f"  - {k}: {v}") for k, v in bukti_harga.items()]
print(\"\"\"
KEPUTUSAN: sinyal fitur lebih kuat -> MATERIAL jadi patokan.
Harga = biaya spesifikasi + premi, lalu dicek masuk rentang Van Westendorp segmen target.
Perang harga di pita 500rb-1jt secara eksplisit ditolak (pita padat, 332 listing).\"\"\")"""))

C.append(nbf.v4.new_markdown_cell("""## 6. Spesifikasi material yang diputuskan

Dari research notes (`reports/Ekspansi gap dan solusi sneakers.md`, Ide 3): pada 30 °C/80% RH yang
mendinginkan adalah **aliran udara**, bukan bahan pendingin. Finishing gel/PCM/cool-touch hanya memberi
sensasi sejuk saat sentuhan pertama dan PCM patut diragukan di atas 30 °C (kapsul tidak sempat membeku
ulang). Ventilasi juga prediktor pertumbuhan bakteri terkuat (R² 0,469 vs suhu 0,318) → ventilasi
sekaligus menjawab bau, didukung perlakuan antimikroba pada insole.

**Spesifikasi inti SPORTZ (dijanjikan, dapat diuji):**

| Komponen | Keputusan | Alasan bukti |
|---|---|---|
| Upper | Engineered mesh terbuka luas di toe box & punggung kaki | 70% keringat kaki dari dorsum; upper terbuka menurunkan suhu 1,2 °C dan RH 8 poin (Liu 2024) |
| Jalur udara | Strobel/footbed berlubang + ventilasi samping midsole **di atas garis cipratan** | Pertukaran udara pasif; pompa bervalve ditolak (biaya + titik gagal) |
| Insole | Spacer knit lepas-pasang, cepat kering, **perlakuan anti-bau/antimikroba** | Menjawab gap IPA terbesar; bisa dijemur (higiene) |
| Lining | Tipis, cepat kering | Janji "cepat kering setelah hujan", bukan "tidak pernah basah" |
| Bukan membran tahan air | Ditolak | Menaikkan Ret, memerangkap panas — bertentangan dengan tujuan utama |
| Bukan gel/PCM/cool-touch | Ditolak sebagai klaim utama | Hanya efek sentuhan pertama; klaim vendor, bukan uji independen |
| Overlay | TPU tipis hemat di titik lipat jari | Abrasi knit; diletakkan sehemat mungkin agar area terbuka tetap besar |
| Outsole | Karet tahan abrasi dengan angka uji (SATRA TM174/ISO 4649) dipublikasikan | Sol cepat aus = keluhan no. 4 (41%); transparansi = pembeda |
| Klaim yang dijanjikan | "Adem karena berventilasi, tidak bau, cepat kering" — dengan kartu uji lab per SKU | Klaim yang bisa dibuktikan, bukan sensasi |"""))

C.append(nbf.v4.new_markdown_cell("""## 7. Rekomendasi harga

Cek silang empat sumber angka:"""))

C.append(nbf.v4.new_code_cell("""cek = pd.Series({
    "Batas bawah VW komuter (PMC)": vw_target["PMC"],
    "Titik harga wajar VW komuter (IDP)": vw_target["IDP"],
    "Titik optimal VW komuter (OPP)": vw_target["OPP"],
    "Batas atas VW komuter (PME)": vw_target["PME"],
    "Median Reebok (penjaga bawah pita)": med["Reebok"],
    "Median adidas (penjaga atas)": med["adidas"],
    "Harga terakhir dibayar, median komuter": target.last_price.median(),
})
print(cek.map(rupiah).to_string())

# Rekomendasi: di dalam rentang VW, di sekitar IDP/OPP, di bawah adidas dan di atas Reebok
harga_rekom = round(vw_target["IDP"] / 10_000) * 10_000  # genapkan ke 10 ribu terdekat
# biaya pabrik dari research notes Ide 4: sneaker buatan ID ~Rp180-280rb; rasio DTC 2,5-3,5x -> 450-980rb
lo, hi = 180_000 * 2.5, 280_000 * 3.5
print(f"\\nKelayakan biaya: COGS Rp180–280rb x rasio DTC 2,5–3,5 -> {rupiah(lo)}–{rupiah(hi)}")
print(f"Harga rekomendasi (sekitar IDP): {rupiah(harga_rekom)} -> dalam rentang VW?",
      vw_target["PMC"] <= harga_rekom <= vw_target["PME"],
      "| dalam rentang biaya?", lo <= harga_rekom <= hi)"""))

C.append(nbf.v4.new_code_cell("""out = {
    "segmen_target": "komuter_kantoran",
    "van_westendorp_komuter": {k: int(vw_target[k]) for k in ["PMC", "PME", "OPP", "IDP"]},
    "van_westendorp_semua": {k: int(vw_all[k]) for k in ["PMC", "PME", "OPP", "IDP"]},
    "harga_rekomendasi_rp": int(harga_rekom),
    "lini_harga": {"unggulan": int(harga_rekom),
                   "catatan": "lini masuk Rp499–599rb (konstruksi lebih sederhana) sebagai opsi ekspansi; diuji terpisah"},
    "premi_hedonik_pct": premi.premi_pct.round(1).to_dict(),
    "hedonic_r2": round(float(m.rsquared), 3),
    "wtp_median_komuter_rp": {k: int(v) for k, v in wtp_tgt.items()},
    "lift_penjualan_ardiles": sinyal.lift.round(2).to_dict(),
    "keputusan": "material-driven: spesifikasi ventilasi + anti-bau jadi patokan; harga = biaya + premi, dicek masuk rentang VW",
    "spesifikasi": ["engineered mesh terbuka (toe box + dorsum)", "strobel/footbed berlubang + ventilasi samping di atas garis cipratan",
                     "insole spacer lepas-pasang + perlakuan anti-bau", "lining tipis cepat kering",
                     "outsole karet dengan angka uji abrasi dipublikasikan", "bukan membran waterproof, bukan gel/PCM"],
    "keterbatasan": ["regresi hedonik hanya pada listing berfitur asli (n=397), premi adalah asosiasi bukan sebab-akibat",
                      "WTP dan VW dari survei semi-sintetis; wajib diuji ulang dengan survei riil",
                      "jumlah terjual hanya tersedia untuk Ardiles"],
}
with open(RES / "07_pricing.json", "w") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
print("tersimpan:", RES / "07_pricing.json")"""))

C.append(nbf.v4.new_markdown_cell("""## 8. Kesimpulan untuk Bab 3.1–3.2

1. **Rentang harga.** Van Westendorp segmen komuter kantoran memberi rentang dapat diterima
   (PMC–PME) dan titik harga wajar (IDP) — angka persis di output Bagian 4. Harga rekomendasi
   diambil di sekitar IDP dan lolos dua cek: di dalam rentang VW *dan* di dalam rentang kelayakan
   biaya (COGS Rp180–280 rb × rasio DTC 2,5–3,5).
2. **Posisi harga.** Di atas Reebok (median Rp799 rb) dan jauh di bawah adidas (median Rp1,5 jt) —
   tepat di pita padat 500 rb–1 jt, sehingga kemenangan harus datang dari diferensiasi fitur.
3. **Material.** Spesifikasi ventilasi + anti-bau yang bisa dibuktikan lab, bukan gimmick pendingin.
   Premi hedonik dan WTP sama-sama mendukung arah ini.
4. **Keputusan eksplisit.** Material-driven, sesuai aturan PLAN: sinyal fitur (gap IPA 1,34;
   0/769 penawaran; WTP positif) lebih kuat daripada sinyal harga."""))

nb["cells"] = C
nbf.write(nb, "notebooks/07_pricing_material.ipynb")
print("written notebooks/07_pricing_material.ipynb,", len(C), "cells")
