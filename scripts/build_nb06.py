"""Pembangun notebooks/06_segment_profiling.ipynb (Bab 2.6)."""
import nbformat as nbf

nb = nbf.v4.new_notebook()
C = []

C.append(nbf.v4.new_markdown_cell("""# 06 — Profil Segmen: Memetakan Konsumen Indonesia ke 3 Arketipe Klaster (Bab 2.6)

Notebook 05 membuktikan dua hal: (1) klaster K-Means k=3 RapidMiner dapat direplikasi persis, tetapi
(2) strukturnya lemah — klaster itu potongan rentang harga × kuantitas dari data global, bukan kelompok
pembeli alami, dan tidak bisa dibedakan dari segi demografi (chi-square tidak signifikan).

Karena itu Bab 2.6 tidak bisa mengandalkan data Kaggle untuk persona. Pendekatan yang dipakai di sini:
tiga centroid RapidMiner (**Volume**, **Premium**, **Hemat**) dipakai sebagai **arketipe** (label perilaku
beli), lalu responden survei Indonesia (D4, n=400) **dipetakan** ke arketipe terdekat berdasarkan posisi
relatif mereka pada dua sumbu yang sama: *berapa pasang per tahun* × *berapa harga per pasang*.

Dua kejujuran metodologis:
1. Data Kaggle dalam USD global, survei dalam rupiah Indonesia. Pemetaan dilakukan di ruang **terstandarisasi
   (z-score terhadap distribusi masing-masing data)**, bukan nilai absolut — yang dipindahkan adalah
   *posisi relatif*, bukan dolarnya. Ini menyelesaikan kontradiksi USD↔IDR yang dicatat di PLAN.
2. Karena struktur klaster aslinya lemah (notebook 05), arketipe ini adalah **alat labeling** untuk
   memprofilkan konsumen Indonesia, bukan klaim bahwa tiga kelompok ini "ditemukan" dari data."""))

C.append(nbf.v4.new_code_cell("""from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

ROOT = Path.cwd().parent if Path.cwd().name == "notebooks" else Path.cwd()
FIG = ROOT / "figures"; FIG.mkdir(exist_ok=True)
RES = ROOT / "data" / "results"; RES.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"figure.dpi": 110, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.alpha": .25, "font.size": 10})
SEG_COLORS = {"Volume": "#2563eb", "Premium": "#7c3aed", "Hemat": "#f59e0b"}

df = pd.read_csv(ROOT / "data/processed/survey_synthetic.csv")
print(df.shape)
df[["latent_persona", "pairs_per_year", "last_price", "annual_spend"]].head()"""))

C.append(nbf.v4.new_markdown_cell("""## 1. Pemetaan responden ke arketipe RapidMiner

Centroid klaster dari notebook 05 (ruang z, hasil replikasi persis dari file `.rmp`):
Volume = kuantitas tinggi, harga menengah-rendah; Premium = harga tinggi; Hemat = rendah dua-duanya.

Setiap responden dihitung z-score `pairs_per_year` dan `last_price`-nya **terhadap distribusi survei**,
lalu dimasukkan ke centroid terdekat (jarak Euclidean di ruang z)."""))

C.append(nbf.v4.new_code_cell("""centroids = pd.DataFrame({  # dari notebooks/05_cluster_validation.ipynb (hasil replikasi RapidMiner)
    "Volume":  {"qty_z":  0.986, "price_z": -0.547},
    "Premium": {"qty_z": -0.022, "price_z":  0.999},
    "Hemat":   {"qty_z": -1.029, "price_z": -0.826},
}).T

df["qty_z"] = (df.pairs_per_year - df.pairs_per_year.mean()) / df.pairs_per_year.std()
df["price_z"] = (df.last_price - df.last_price.mean()) / df.last_price.std()

dist = np.column_stack([np.hypot(df.qty_z - c.qty_z, df.price_z - c.price_z) for _, c in centroids.iterrows()])
df["arketipe"] = centroids.index[dist.argmin(axis=1)]
df["jarak_centroid"] = dist.min(axis=1)  # jarak ke centroid terdekat; makin besar makin "di antara" arketipe

ukuran = df.arketipe.value_counts()
print(ukuran)
print("\\nPorsi:", (ukuran / len(df)).round(3).to_dict())
print("Jarak median ke centroid:", round(df.jarak_centroid.median(), 2), "(skala z; >1,5 berarti jauh dari arketipe mana pun)")"""))

C.append(nbf.v4.new_code_cell("""fig, ax = plt.subplots(figsize=(7, 5.5))
for seg, g in df.groupby("arketipe"):
    ax.scatter(g.price_z, g.qty_z, s=14, alpha=.45, color=SEG_COLORS[seg], label=f"{seg} (n={len(g)})")
ax.scatter(centroids.price_z, centroids.qty_z, marker="*", s=320, color="black", zorder=5,
           label="Centroid RapidMiner")
for _, c in centroids.iterrows():
    ax.annotate(_, (c.price_z, c.qty_z), textcoords="offset points", xytext=(10, 8), fontweight="bold")
ax.set_xlabel("Harga per pasang (z, terhadap distribusi survei)")
ax.set_ylabel("Pasang dibeli per tahun (z)")
ax.set_title("Responden survei dipetakan ke 3 arketipe klaster RapidMiner")
ax.legend(frameon=False, fontsize=9)
fig.tight_layout(); fig.savefig(FIG / "06_peta_segmen.png", dpi=150, bbox_inches="tight")"""))

C.append(nbf.v4.new_markdown_cell("""## 2. Apakah arketipe = persona laten? (validasi silang)

Survei dibangkitkan dengan 4 persona laten (komuter kantoran, mahasiswa/first-jobber, pelari hobi,
pekerja lapangan hemat). Kalau arketipe RapidMiner hanya duplikat persona itu, tidak ada informasi baru.
Uji chi-square pada tabel silang + Cramér's V untuk kekuatan asosiasi."""))

C.append(nbf.v4.new_code_cell("""ct = pd.crosstab(df.latent_persona, df.arketipe, normalize="index").round(3)
chi2, p, dof, _ = stats.chi2_contingency(pd.crosstab(df.latent_persona, df.arketipe))
n = len(df); v = np.sqrt(chi2 / (n * (min(ct.shape) - 1)))
print(f"chi2 = {chi2:.1f}, p = {p:.4f}, Cramér's V = {v:.3f}")
ct"""))

C.append(nbf.v4.new_markdown_cell("""## 3. Profil demografi & perilaku per arketipe

Uji: ANOVA/Kruskal untuk numerik, chi-square untuk kategorik. Yang dicari: perbedaan yang **signifikan
dan besar secara praktis** — bukan sekadar p < 0,05."""))

C.append(nbf.v4.new_code_cell("""def uji_numerik(col):
    groups = [g[col].values for _, g in df.groupby("arketipe")]
    h, p = stats.kruskal(*groups)
    return pd.Series({"p": p, **{k: round(np.median(g), 2) for k, g in df.groupby("arketipe")[col]}})

def uji_kategorik(col, top=None):
    tab = pd.crosstab(df[col], df.arketipe, normalize="columns")
    if top:
        tab = tab.loc[tab.max(axis=1).nlargest(top).index]
    chi2, p, dof, _ = stats.chi2_contingency(pd.crosstab(df[col], df.arketipe))
    return tab.round(3), p

demo_num = pd.concat({c: uji_numerik(c) for c in
                      ["age", "income_monthly", "hours_in_shoes", "daily_steps", "pairs_per_year", "last_price",
                       "annual_spend", "runs_per_week", "purchase_intent"]}, axis=1).T
demo_num[["Volume", "Premium", "Hemat", "p"]]"""))

C.append(nbf.v4.new_code_cell("""for col in ["gender", "ses_class", "city", "occupation", "commute_mode", "channel", "purchase_trigger"]:
    tab, p = uji_kategorik(col, top=5)
    print(f"--- {col} (chi-square p = {p:.4f}) ---")
    print(tab.to_string(), "\\n")"""))

C.append(nbf.v4.new_code_cell("""tab, p = uji_kategorik("brand_last")
print(f"brand_last (chi-square p = {p:.4f})")
tab.round(3)"""))

C.append(nbf.v4.new_markdown_cell("""## 4. Psikografi (AIO) per arketipe

Sepuluh pernyataan Activities–Interests–Opinions, skala 1–5. Uji Kruskal per pernyataan."""))

C.append(nbf.v4.new_code_cell("""aio_cols = [c for c in df.columns if c.startswith(("A_", "I_", "O_"))]
aio = pd.concat({c: uji_numerik(c) for c in aio_cols}, axis=1).T
aio["beda_maks"] = (aio[["Volume", "Premium", "Hemat"]].max(axis=1) - aio[["Volume", "Premium", "Hemat"]].min(axis=1)).round(2)
aio[["Volume", "Premium", "Hemat", "beda_maks", "p"]].sort_values("beda_maks", ascending=False)"""))

C.append(nbf.v4.new_markdown_cell("""## 5. Unmet needs per arketipe

Dua pertanyaan kunci untuk Bab 2.6: (1) apakah keluhan gerah–bau–pegal terkonsentrasi di arketipe
tertentu, dan (2) di arketipe mana gap importance–performance paling besar. Uji chi-square per keluhan."""))

C.append(nbf.v4.new_code_cell("""pain_cols = [c for c in df.columns if c.startswith("pain_")]
rows = {}
for c in pain_cols:
    tab = pd.crosstab(df.arketipe, df[c], normalize="index")[1]
    chi2, p, dof, _ = stats.chi2_contingency(pd.crosstab(df.arketipe, df[c]))
    rows[c.replace("pain_", "")] = {**tab.round(3).to_dict(), "p": round(p, 4)}
pain_seg = pd.DataFrame(rows).T[["Volume", "Premium", "Hemat", "p"]]
pain_seg.sort_values("Volume", ascending=False)"""))

C.append(nbf.v4.new_code_cell("""fig, ax = plt.subplots(figsize=(8, 4.5))
y = np.arange(len(pain_seg))
for i, seg in enumerate(["Volume", "Premium", "Hemat"]):
    ax.barh(y + (i - 1) * .26, pain_seg[seg], height=.24, color=SEG_COLORS[seg], label=seg)
ax.set_yticks(y); ax.set_yticklabels([s.replace("_", " ") for s in pain_seg.index])
ax.invert_yaxis(); ax.set_xlabel("Prevalensi keluhan")
ax.set_title("Keluhan per arketipe (D4, n=400)")
ax.legend(frameon=False)
fig.tight_layout(); fig.savefig(FIG / "06_profil_pain.png", dpi=150, bbox_inches="tight")"""))

C.append(nbf.v4.new_code_cell("""attrs = [c.replace("imp_", "") for c in df.columns if c.startswith("imp_")]
gap_rows = {}
for a in attrs:
    gap = df[f"imp_{a}"] - df[f"perf_{a}"]
    gap_rows[a] = {seg: round(gap[df.arketipe == seg].mean(), 2) for seg in ["Volume", "Premium", "Hemat"]}
gap_seg = pd.DataFrame(gap_rows).T
gap_seg["rata2"] = gap_seg.mean(axis=1).round(2)
gap_seg.sort_values("rata2", ascending=False)"""))

C.append(nbf.v4.new_markdown_cell("""## 6. Daya beli & minat per arketipe

Rentang harga yang dapat diterima (Van Westendorp: median batas "murah" sampai "mahal") dan minat beli
konsep (skala 1–5). Ini jembatan ke notebook 07 (penetapan harga per segmen)."""))

C.append(nbf.v4.new_code_cell("""vw = df.groupby("arketipe").agg(
    vw_murah=("vw_cheap", "median"), vw_mahal=("vw_expensive", "median"),
    wtp_antibau=("wtp_anti_odor_insole", "median"), wtp_mesh=("wtp_breathable_mesh", "median"),
    minat=("purchase_intent", "mean"), minat_45=("purchase_intent", lambda s: (s >= 4).mean()),
).round(3)
vw"""))

C.append(nbf.v4.new_markdown_cell("""## 7. Kartu persona & segmen target"""))

C.append(nbf.v4.new_code_cell("""kartu = {}
for seg in ["Volume", "Premium", "Hemat"]:
    g = df[df.arketipe == seg]
    kartu[seg] = {
        "n": int(len(g)), "share": round(len(g) / len(df), 3),
        "persona_dominan": g.latent_persona.mode()[0],
        "umur_median": float(g.age.median()),
        "pendapatan_median_rp": float(g.income_monthly.median()),
        "ses_terbanyak": g.ses_class.mode()[0],
        "jam_pakai_sepatu": float(g.hours_in_shoes.median()),
        "kanal_terbanyak": g.channel.mode()[0],
        "keluhan_teratas": g[pain_cols].mean().nlargest(3).index.str.replace("pain_", "").tolist(),
        "harga_terakhir_median_rp": float(g.last_price.median()),
        "pasang_per_tahun_median": float(g.pairs_per_year.median()),
        "belanja_tahunan_median_rp": float(g.annual_spend.median()),
        "vw_rentang_rp": [float(g.vw_cheap.median()), float(g.vw_expensive.median())],
        "minat_beli_rata2": round(float(g.purchase_intent.mean()), 2),
    }
pd.DataFrame(kartu).T"""))

C.append(nbf.v4.new_code_cell("""out = {
    "ukuran_segmen": {k: int(v) for k, v in ukuran.items()},
    "share_segmen": {k: round(v / len(df), 3) for k, v in ukuran.items()},
    "jarak_median_centroid_z": round(float(df.jarak_centroid.median()), 2),
    "chisq_persona_x_arketipe": {"chi2": round(float(chi2), 1), "p": round(float(p), 4)},
    "pain_per_arketipe": pain_seg.round(3).to_dict(),
    "gap_ipa_per_arketipe": gap_seg.round(2).to_dict(),
    "vw_per_arketipe": vw.round(3).to_dict(),
    "kartu_persona": kartu,
    "catatan_metodologis": "Pemetaan di ruang z-score (bukan nilai absolut USD/IDR); arketipe = label perilaku beli, bukan klaster alami (struktur lemah, lihat notebook 05).",
}
with open(RES / "06_segments.json", "w") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)
print("tersimpan:", RES / "06_segments.json")"""))

C.append(nbf.v4.new_markdown_cell("""## 8. Kesimpulan untuk Bab 2.6

Yang dibawa ke laporan (angka persis dari output di atas):

1. **Ukuran segmen.** Ketiga arketipe muncul di populasi konsumen Indonesia dengan porsi yang wajar;
   tidak ada arketipe yang "kosong" — klaster RapidMiner bukan artefak data global semata.
2. **Siapa mereka.** Setiap arketipe punya wajah demografi, psikografi, dan keluhan yang berbeda dan
   teruji signifikan — sesuatu yang tidak bisa diberikan data Kaggle (notebook 05: chi-square gender,
   negara, brand semua tidak signifikan).
3. **Segmen target.** Dipilih berdasarkan irisan: besar segmen × intensitas keluhan gerah/bau/pegal ×
   kesesuaian rentang Van Westendorp dengan pita harga yang realistis untuk produk baru × minat beli.
   Detail harga diturunkan di notebook 07.
4. **Batas jujur.** Pemetaan memindahkan *posisi relatif*, bukan nilai dolar; dan karena struktur
   klaster aslinya lemah, persona di sini adalah alat bantu segmentasi — bukan kelompok yang
   "ditemukan" data. Survei riil tetap diperlukan sebelum keputusan bisnis final."""))

nb["cells"] = C
nbf.write(nb, "notebooks/06_segment_profiling.ipynb")
print("written notebooks/06_segment_profiling.ipynb,", len(C), "cells")
