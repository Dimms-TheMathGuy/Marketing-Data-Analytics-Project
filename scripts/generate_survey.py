"""Generator survei konsumen SEMI-SINTETIS (n=400) untuk SPORTZ.

Setiap distribusi dikalibrasi ke angka riil (lihat ANCHORS dan data/processed/survey_dictionary.csv).
Seluruh baris diberi is_synthetic=1. Struktur laten (4 persona) adalah ASUMSI peneliti;
pola antar-segmen harus diuji ulang dengan survei riil sebelum dipakai untuk keputusan bisnis.
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "processed"
rng = np.random.default_rng(2026)
N = 400

# ---- Anchor riil ---------------------------------------------------------------------------------
ANCHORS = {
    "importance_rank": "Kurious-KIC Feb 2023 (n=399): nyaman 81,7% > desain 68,4% > harga 63,9% > awet 57,1%; Jakpat 2024: ukuran 66%",
    "pain_rank": "Google Trends ID 2019-2026 (rata-rata indeks): kaki bau 41 > kaki berkeringat 30 > sepatu bau 22 >> sepatu panas 5,5 > jamur 4",
    "daily_use": "Ulasan sepatu running (n=101 yang menyebut konteks): 75% pemakaian harian, 55% olahraga, 30% keduanya",
    "brand": "Top Brand Index 2026 sepatu olahraga: adidas 35,6; Nike 12,2; Ardiles 12,0; Reebok 6,8; Airwalk 5,8",
    "price": "Katalog resmi 2026: median Ardiles 490rb, 910 630rb, Reebok 799rb, adidas 1,5jt, Nike 2,45jt",
    "counterfeit": "Litbang Kompas Jul 2025: 40,5% beli sneakers palsu karena harga murah",
    "employment": "BPS Agustus 2025: pekerja formal 42,2%",
    "local_pref": "Jakpat 2025: 95% pilih produk lokal, alasan utama harga lebih murah (72%)",
}

PERSONAS = {  # proporsi, umur (mean, sd), P(perempuan), pendapatan median (Rp juta), sigma log
    "komuter_kantoran": dict(p=.34, age=(29, 4), fem=.50, inc=7.0, s=.40, hours=(10, 1.0), runs=.8, pairs=1.8, price_share=.10),
    "mahasiswa_firstjobber": dict(p=.24, age=(21.5, 2), fem=.56, inc=2.8, s=.40, hours=(7.5, 1.2), runs=.7, pairs=2.0, price_share=.16),
    "pelari_hobi": dict(p=.14, age=(30, 5), fem=.40, inc=11.0, s=.45, hours=(9, 1.2), runs=3.2, pairs=3.0, price_share=.14),
    "pekerja_lapangan_hemat": dict(p=.28, age=(30, 6), fem=.32, inc=3.8, s=.35, hours=(11, 1.0), runs=.3, pairs=1.2, price_share=.10),
}
names = list(PERSONAS)
persona = rng.choice(names, N, p=[PERSONAS[k]["p"] for k in names])
P = lambda key: np.array([PERSONAS[x][key] for x in persona])

df = pd.DataFrame({"resp_id": [f"R{i:03d}" for i in range(1, N + 1)], "latent_persona": persona})
age_mu = np.array([PERSONAS[x]["age"][0] for x in persona]); age_sd = np.array([PERSONAS[x]["age"][1] for x in persona])
df["age"] = np.clip(rng.normal(age_mu, age_sd), 18, 45).round().astype(int)
df["gender"] = np.where(rng.random(N) < P("fem"), "Perempuan", "Laki-laki")
cities = {"Jabodetabek": .40, "Surabaya": .12, "Bandung": .12, "Medan": .08, "Semarang": .07, "Yogyakarta": .07, "Makassar": .07, "Denpasar": .07}
df["city"] = rng.choice(list(cities), N, p=list(cities.values()))

occ_map = {
    "komuter_kantoran": (["Karyawan swasta", "PNS/BUMN", "Tenaga kesehatan"], [.70, .18, .12]),
    "mahasiswa_firstjobber": (["Mahasiswa", "Karyawan swasta (≤2 th)", "Freelancer"], [.60, .30, .10]),
    "pelari_hobi": (["Karyawan swasta", "Wiraswasta", "PNS/BUMN", "Profesional"], [.50, .20, .10, .20]),
    "pekerja_lapangan_hemat": (["Retail/F&B staff", "Ojol/kurir", "Wiraswasta kecil", "Buruh/teknisi"], [.30, .25, .25, .20]),
}
df["occupation"] = [rng.choice(occ_map[p][0], p=occ_map[p][1]) for p in persona]
df["education"] = np.where(persona == "pekerja_lapangan_hemat", rng.choice(["SMA/SMK", "D3", "S1"], N, p=[.65, .15, .20]),
                           rng.choice(["SMA/SMK", "D3", "S1", "S2"], N, p=[.15, .12, .63, .10]))
city_mult = np.where(df.city == "Jabodetabek", 1.25, np.where(df.city.isin(["Surabaya", "Bandung", "Denpasar"]), 1.0, .88))
df["income_monthly"] = (np.exp(rng.normal(np.log(P("inc") * 1e6), P("s"))) * city_mult / 50_000).round() * 50_000


def ses(x):  # pendekatan kelas sosial berbasis pendapatan bulanan individu (asumsi)
    return "A" if x >= 10e6 else "B" if x >= 6e6 else "C1" if x >= 4e6 else "C2" if x >= 2.5e6 else "D"


df["ses_class"] = df.income_monthly.map(ses)

# ---- Perilaku -------------------------------------------------------------------------------------
hmu = np.array([PERSONAS[x]["hours"][0] for x in persona]); hsd = np.array([PERSONAS[x]["hours"][1] for x in persona])
df["hours_in_shoes"] = np.clip(rng.normal(hmu, hsd), 4, 14).round(1)
commute_p = np.where(df.city == "Jabodetabek", 1, 0)
df["commute_mode"] = [rng.choice(["Motor", "KRL/MRT/TransJakarta", "Mobil", "Jalan kaki/sepeda"], p=[.45, .35, .12, .08] if c else [.70, .07, .15, .08]) for c in commute_p]
df.loc[persona == "pekerja_lapangan_hemat", "commute_mode"] = rng.choice(["Motor", "KRL/MRT/TransJakarta", "Jalan kaki/sepeda"], (persona == "pekerja_lapangan_hemat").sum(), p=[.8, .1, .1])
df["runs_per_week"] = rng.poisson(P("runs"))
df["daily_steps"] = np.clip(rng.normal(5200 + 450 * df.hours_in_shoes - 3000 + 900 * df.runs_per_week, 1500), 2000, 20000).round(-2)
df["use_work_campus"] = (rng.random(N) < np.where(persona == "pelari_hobi", .70, .90)).astype(int)
df["use_sport"] = (rng.random(N) < np.clip(.25 + .12 * df.runs_per_week, 0, .97)).astype(int)
df["use_hangout"] = (rng.random(N) < np.where(persona == "mahasiswa_firstjobber", .80, .55)).astype(int)
df["pairs_per_year"] = rng.poisson(P("pairs") - .6) + 1

# harga beli terakhir ~ share pendapatan, dikoreksi agar median keseluruhan ≈ kisaran lokal-ke-mid (Rp500-800rb)
raw_price = P("price_share") * df.income_monthly * np.exp(rng.normal(0, .35, N))
df["last_price"] = (np.clip(raw_price, 150_000, 4_000_000) / 25_000).round() * 25_000
df["annual_spend"] = df.last_price * df.pairs_per_year


def brand_by_price(p):
    if p >= 1_800_000:
        w = {"Nike": .40, "adidas": .40, "Lainnya global (NB/Asics/Hoka)": .20}
    elif p >= 1_000_000:
        w = {"adidas": .45, "Nike": .20, "Reebok": .10, "Lainnya global (NB/Asics/Hoka)": .15, "Lokal (Ortuseight/910/Ardiles)": .10}
    elif p >= 500_000:
        w = {"adidas": .30, "Lokal (Ortuseight/910/Ardiles)": .35, "Reebok": .10, "Nike": .05, "KW/tanpa merek": .20}
    else:
        w = {"Lokal (Ortuseight/910/Ardiles)": .40, "KW/tanpa merek": .40, "adidas": .10, "Airwalk/lainnya": .10}
    return rng.choice(list(w), p=list(w.values()))


df["brand_last"] = df.last_price.map(brand_by_price)
df["channel"] = rng.choice(["Marketplace", "Official store online", "Toko fisik/mal", "Outlet/diskon"], N, p=[.55, .15, .24, .06])
df["purchase_trigger"] = rng.choice(["Sepatu lama rusak", "Lebaran/THR", "Harbolnas/promo", "Ingin model baru"], N, p=[.36, .27, .22, .15])

# ---- Importance & performance (Likert 1-5) ---------------------------------------------------------
ATTR = {  # base importance (dikalibrasi ke urutan KIC/Jakpat), base performance sepatu sekarang
    "nyaman_empuk": (4.55, 3.70), "ukuran_pas": (4.35, 3.80), "desain_bisa_ke_kantor": (4.05, 3.60),
    "harga_terjangkau": (4.00, 3.35), "awet_sol_kuat": (3.95, 3.30), "sirkulasi_udara_adem": (3.90, 2.95),
    "anti_bau": (3.85, 2.70), "ringan": (3.75, 3.55), "grip_anti_selip": (3.55, 3.40), "cepat_kering_mudah_cuci": (3.40, 2.85),
}
adj = {  # penyesuaian importance per persona
    "komuter_kantoran": {"desain_bisa_ke_kantor": .35, "anti_bau": .25, "sirkulasi_udara_adem": .25, "nyaman_empuk": .15},
    "mahasiswa_firstjobber": {"harga_terjangkau": .45, "desain_bisa_ke_kantor": -.10, "ringan": .10},
    "pelari_hobi": {"ringan": .55, "nyaman_empuk": .25, "grip_anti_selip": .40, "harga_terjangkau": -.55, "desain_bisa_ke_kantor": -.40},
    "pekerja_lapangan_hemat": {"awet_sol_kuat": .60, "harga_terjangkau": .45, "anti_bau": .30, "cepat_kering_mudah_cuci": .35, "desain_bisa_ke_kantor": -.70},
}
hours_z = (df.hours_in_shoes - df.hours_in_shoes.mean()) / df.hours_in_shoes.std()
for a, (bi, bp) in ATTR.items():
    mu = bi + np.array([adj[x].get(a, 0) for x in persona])
    if a in ("anti_bau", "sirkulasi_udara_adem", "nyaman_empuk"):
        mu = mu + .15 * hours_z
    df[f"imp_{a}"] = np.clip(np.rint(rng.normal(mu, .65)), 1, 5).astype(int)
    perf_mu = bp + .25 * np.log(df.last_price / 600_000)  # sepatu lebih mahal dinilai sedikit lebih baik
    df[f"perf_{a}"] = np.clip(np.rint(rng.normal(perf_mu, .75)), 1, 5).astype(int)

# ---- Pain points (biner) ---------------------------------------------------------------------------
pain_base = {"kaki_berkeringat": .48, "sepatu_bau": .42, "pegal_setelah_seharian": .45, "sol_cepat_aus": .28,
             "basah_kena_hujan": .33, "ukuran_tidak_pas_online": .22, "terlalu_sporty_untuk_kantor": .18, "sepatu_panas": .12}
for k, b in pain_base.items():
    lo = np.log(b / (1 - b)) + .35 * hours_z
    if k in ("sol_cepat_aus", "basah_kena_hujan"):
        lo = lo + np.where(df.commute_mode == "Motor", .5, 0) + np.where(persona == "pekerja_lapangan_hemat", .5, 0)
    if k == "terlalu_sporty_untuk_kantor":
        lo = lo + np.where(persona == "komuter_kantoran", 1.0, -.6)
    if k == "pegal_setelah_seharian":
        lo = lo - .4 * np.log(df.last_price / 600_000)
    df[f"pain_{k}"] = (rng.random(N) < 1 / (1 + np.exp(-lo))).astype(int)

# ---- AIO (Likert 1-5) ------------------------------------------------------------------------------
AIO = {
    "A_olahraga_rutin": {"pelari_hobi": 4.6, "komuter_kantoran": 3.0, "mahasiswa_firstjobber": 3.1, "pekerja_lapangan_hemat": 2.4},
    "A_ikut_event_lari": {"pelari_hobi": 4.2, "komuter_kantoran": 2.4, "mahasiswa_firstjobber": 2.6, "pekerja_lapangan_hemat": 1.6},
    "A_nongkrong_mal_cafe": {"pelari_hobi": 3.2, "komuter_kantoran": 3.4, "mahasiswa_firstjobber": 4.2, "pekerja_lapangan_hemat": 2.6},
    "I_fashion_tren": {"pelari_hobi": 3.0, "komuter_kantoran": 3.5, "mahasiswa_firstjobber": 4.2, "pekerja_lapangan_hemat": 2.5},
    "I_kesehatan_kebugaran": {"pelari_hobi": 4.6, "komuter_kantoran": 3.7, "mahasiswa_firstjobber": 3.4, "pekerja_lapangan_hemat": 3.0},
    "I_teknologi_material": {"pelari_hobi": 4.1, "komuter_kantoran": 3.2, "mahasiswa_firstjobber": 3.0, "pekerja_lapangan_hemat": 2.6},
    "O_bangga_produk_lokal": {"pelari_hobi": 3.6, "komuter_kantoran": 3.7, "mahasiswa_firstjobber": 3.9, "pekerja_lapangan_hemat": 3.9},
    "O_brand_global_lebih_bergengsi": {"pelari_hobi": 3.4, "komuter_kantoran": 3.2, "mahasiswa_firstjobber": 3.6, "pekerja_lapangan_hemat": 2.8},
    "O_rela_bayar_lebih_untuk_nyaman": {"pelari_hobi": 4.3, "komuter_kantoran": 3.9, "mahasiswa_firstjobber": 3.2, "pekerja_lapangan_hemat": 3.0},
    "O_cek_review_sebelum_beli": {"pelari_hobi": 4.4, "komuter_kantoran": 4.0, "mahasiswa_firstjobber": 4.1, "pekerja_lapangan_hemat": 3.4},
}
for k, m in AIO.items():
    df[k] = np.clip(np.rint(rng.normal([m[x] for x in persona], .75)), 1, 5).astype(int)

# ---- Van Westendorp (Rp) untuk konsep: "sepatu running-harian, ringan, mesh bersirkulasi, insole anti-bau, tampilan rapi kantor"
ref = np.clip(.09 * df.income_monthly, 280_000, 1_600_000) * np.exp(rng.normal(0, .18, N))
ref = ref * np.where(persona == "pelari_hobi", 1.25, 1) * np.where(persona == "mahasiswa_firstjobber", .9, 1)
mult = np.sort(np.column_stack([rng.normal(.50, .07, N), rng.normal(.75, .07, N), rng.normal(1.30, .10, N), rng.normal(1.75, .15, N)]), axis=1)
for i, c in enumerate(["vw_too_cheap", "vw_cheap", "vw_expensive", "vw_too_expensive"]):
    df[c] = (ref * mult[:, i] / 25_000).round().astype(int) * 25_000
for a, b in [("vw_too_cheap", "vw_cheap"), ("vw_cheap", "vw_expensive"), ("vw_expensive", "vw_too_expensive")]:
    df[b] = np.maximum(df[b], df[a] + 25_000)

# ---- WTP tambahan per fitur (Rp) & minat beli konsep -------------------------------------------------
wtp_base = {"anti_odor_insole": 45_000, "breathable_mesh": 40_000, "foam_premium": 90_000, "office_look_design": 50_000, "water_resistant": 60_000, "carbon_plate": 150_000}
inc_f = (df.income_monthly / 5e6) ** .5
for f, b in wtp_base.items():
    tilt = 1.0
    if f == "carbon_plate":
        tilt = np.where(persona == "pelari_hobi", 2.5, .3)
    if f == "office_look_design":
        tilt = np.where(persona == "komuter_kantoran", 1.8, .7)
    if f in ("anti_odor_insole", "breathable_mesh"):
        tilt = 1 + .6 * (df.pain_kaki_berkeringat + df.pain_sepatu_bau)
    df[f"wtp_{f}"] = (np.clip(b * inc_f * tilt * np.exp(rng.normal(0, .5, N)), 0, 600_000) / 5_000).round() * 5_000

pi_lin = (-1.2 + .9 * df.use_work_campus + .5 * df.pain_kaki_berkeringat + .5 * df.pain_sepatu_bau + .4 * df.pain_pegal_setelah_seharian
          + .35 * (df.O_bangga_produk_lokal - 3) + .3 * (df.O_rela_bayar_lebih_untuk_nyaman - 3) - .35 * (df.O_brand_global_lebih_bergengsi - 3)
          + .25 * hours_z + rng.normal(0, .8, N))
df["purchase_intent"] = np.clip(np.rint(3 + pi_lin), 1, 5).astype(int)
df["is_synthetic"] = 1
df["synthetic_method"] = "persona-latent + kalibrasi anchor riil (scripts/generate_survey.py, seed 2026)"
df.to_csv(OUT / "survey_synthetic.csv", index=False)

dic = pd.DataFrame([
    ("demografi (age, gender, city, occupation, education)", "BPS Sakernas Ags 2025 (formal 42,2%), sebaran kota besar; persona = asumsi"),
    ("income_monthly, ses_class", "Lognormal per persona, pengali kota; SES = ambang pendapatan individu (asumsi: A≥10jt, B 6-10, C1 4-6, C2 2,5-4, D<2,5)"),
    ("hours_in_shoes, commute_mode, daily_steps, runs_per_week", "Asumsi berbasis persona; dominasi motor sesuai pola transportasi kota ID"),
    ("use_* (kerja/olahraga/hangout)", ANCHORS["daily_use"]),
    ("last_price, brand_last", ANCHORS["price"] + "; " + ANCHORS["brand"]),
    ("imp_* / perf_*", ANCHORS["importance_rank"]),
    ("pain_*", ANCHORS["pain_rank"]),
    ("A_/I_/O_ (AIO)", "Asumsi per persona; O_bangga_produk_lokal mengacu " + ANCHORS["local_pref"]),
    ("vw_* (Van Westendorp)", "Harga referensi ≈ 9% pendapatan bulanan (dibatasi 280rb-1,6jt) dengan rasio tipikal PSM"),
    ("wtp_*", "Asumsi premium fitur, diskalakan √pendapatan dan pain point"),
    ("purchase_intent", "Model logit-like dari pemakaian harian, pain point, sikap lokal vs global"),
], columns=["kolom", "sumber_kalibrasi"])
dic.to_csv(OUT / "survey_dictionary.csv", index=False)
pd.Series(ANCHORS).to_csv(OUT / "survey_anchors.csv", header=["anchor"])
print(df.shape); print(df.latent_persona.value_counts()); print(df.last_price.describe().round(-3))
