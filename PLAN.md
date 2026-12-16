# Rencana Analisis Data — SPORTZ (Group 6, LA21)

Prinsip dari dosen: semua klaim berbasis data; data **tidak boleh full dummy**. Ambil data asli dulu (scraping atau sumber publik), lalu tambah fitur sintetis atau isi missing value bila perlu. Setiap baris atau kolom sintetis ditandai `is_synthetic` / `source`. Clustering tetap pakai hasil RapidMiner; analisis lainnya di Python.

---

## 0. Kondisi laporan sekarang (dari Google Doc dan PDF)

| Bagian | Status | Yang kurang menurut tuntutan dosen |
|---|---|---|
| 1.1 Scope | Ada (industri sportswear → sepatu olahraga) | Sub-industri "sports/running sneakers dual-use" belum divalidasi dengan data |
| 1.2 Market size & growth | Kinerja global Nike/adidas, TBI 2022–2026 | Ukuran dan pertumbuhan pasar **Indonesia**, tren minat dari waktu ke waktu |
| 1.3 Customer needs & tren | Belum ada data | Kebutuhan yang belum terpenuhi + validasinya, tren konsumsi |
| 1.4–1.5 Brand & kompetisi | Cukup lengkap | Positioning map (harga, kualitas, distribusi, komunikasi; komentar dosen [a]) |
| 2.1 Business problem | **Kosong** | Gap + alasan brand lama belum menjawab + tujuan bisnis (komentar dosen [c]) |
| 2.2 Konsep brand | Pekerja kantoran 22–35, *cooling sensation gel* | Belum ada bukti bahwa target ini ada, punya keluhan itu, dan mau bayar |
| 2.3–2.6 Cluster | K-Means k=3 di RapidMiner, Kaggle 185 baris, hanya Quantity + Unit Price | k tidak diuji (padahal Tabel 2.8 menjanjikan uji k=2–8); data global tanpa demografi/psikografi |
| 7P Price | **Kosong** | Penentuan rentang harga berbasis data |
| 3.3–3.4 | **Belum ada** | Cost-benefit, roadmap |

**Tiga kontradiksi yang harus diselesaikan dengan data:**
1. Hasil cluster bilang "segmen premium terbesar → posisi premium", tapi konsep brand adalah sepatu harian untuk fresh grad sampai profesional muda, dan TBI menunjukkan merek terjangkau (Ardiles, Reebok, Airwalk) yang naik.
2. Klaster dibentuk dari transaksi global dalam USD, padahal keputusan harga untuk pasar Indonesia dalam rupiah.
3. Fitur "cooling gel": riset kita sebelumnya (`reports/Ekspansi gap dan solusi sneakers.md`, Ide 3) menemukan bahwa pada 30 °C/80% RH yang mendinginkan adalah **ventilasi dan aliran udara**. Bahan pendingin (gel/PCM/cool-touch) cuma memberi sensasi sejuk saat sentuhan pertama. Ini input langsung untuk keputusan material.

---

## 1. Validasi sub-industri: sports/running shoes yang juga dipakai harian

Hipotesis: di Indonesia, sepatu olahraga/running banyak dipakai untuk aktivitas non-olahraga (kerja, kuliah, jalan, harian).

| Bukti | Data | Uji |
|---|---|---|
| Minat pencarian | Google Trends ID 2019–2026: "sepatu lari", "sepatu running", "sneakers", "sepatu kerja", "sepatu kantor" + related queries | Tren, korelasi, porsi related queries yang bernada harian |
| Pemakaian nyata | Ulasan produk sepatu running/olahraga (D3) | % ulasan yang menyebut konteks harian (kerja, kantor, kuliah, seharian, jalan) vs olahraga (lari, gym, jogging); uji proporsi |
| Kategori resmi | Top Brand "Sepatu Olahraga" (sudah ada) | — |
| Pernyataan konsumen | Survei (D4): occasion of use | Proporsi + CI |

Kalau porsi pemakaian harian signifikan, scope 1.1 menjadi "sport-lifestyle / dual-use running sneakers". Kalau tidak, scope disempitkan.

---

## 2. Dataset

| ID | Dataset | Sumber asli | Tambahan sintetis |
|---|---|---|---|
| D1 | Tren & pasar | Google Trends (pytrends); Statista (angka publik footwear Indonesia); BPS (penduduk bekerja 22–35 perkotaan, pengeluaran); BMKG (suhu/RH kota besar); TBI 2022–2026 | — |
| D2 | Katalog produk pesaing | Scraping marketplace/situs resmi: Nike, adidas, Ardiles, Reebok, Airwalk + brand lokal dan Tiongkok di kategori running/olahraga (Ortuseight, 910, 361°, Xtep, dll.). Kolom: brand, model, sub-kategori, harga, harga coret, rating, jumlah ulasan, terjual, material upper/midsole/outsole, fitur (mesh, cushioning, anti-bau) | Isi material/fitur yang tidak tertulis di deskripsi |
| D3 | Ulasan konsumen | Teks ulasan dari produk D2 | Augmentasi bila ulasan per brand terlalu sedikit, proporsi aspek mengikuti data asli |
| D4 | Survei konsumen semi-sintetis (n≈400) | Distribusi diturunkan dari data asli: BPS (umur, pekerjaan, pendapatan), proporsi keluhan dari D3, sebaran harga dari D2 | Respons individu: demografi, SES, pekerjaan, jam pakai sepatu/hari, commuting, occasion, **AIO**, media habit, brand yang dimiliki, importance & satisfaction per atribut, Van Westendorp (4 pertanyaan harga), minat fitur ventilasi/cooling |
| D5 | Kaggle Sneakers & Streetwear Sales 2022 | Dataset yang dipakai teammate | — |

---

## 3. Analisis Python → subbab

| Subbab | Notebook | Analisis | Output |
|---|---|---|---|
| 1.1 | `01_scope_validation` | Bagian 1 di atas | Definisi sub-industri + angka |
| 1.2 | `02_market_trends` | Tren Google Trends, musiman (Lebaran, akhir tahun), CAGR dari angka publik, tren TBI | Grafik tren, ukuran pasar |
| 1.3 | `03_customer_needs` | Sentimen per aspek dari ulasan (kenyamanan, panas/lembap/bau, keawetan, ukuran, berat, desain, harga) + Importance-Performance Analysis dari D4 | Daftar unmet needs dan validasinya |
| 1.4–1.5 | `04_competitive_map` | Tangga harga per brand, perceptual map (harga × rating/kualitas material), sebaran kanal | Positioning map, celah kosong |
| 2.1–2.2 | — | Skor gap dari 1.3 + posisi kosong dari 1.5 | Business problem + konsep yang sudah divalidasi |
| 2.3–2.5 | `05_cluster_validation` | Replikasi k=3 di Python pada 185 baris yang sama; elbow, silhouette, Davies-Bouldin untuk k=2–8 | Bukti bahwa k=3 layak, atau laporan jujur kalau tidak |
| 2.6 | `06_segment_profiling` | Responden D4 dipetakan ke 3 arketipe klaster RapidMiner (volume, premium, hemat) berdasarkan harga per pasang × jumlah pasang per tahun, lalu diprofilkan: demografi, AIO, SES, unmet needs (chi-square/ANOVA) | Persona + segmen target |
| 3.1–3.2 | `07_pricing_material` | Lihat Bagian 4 | Rentang harga, spesifikasi material, STP + 7P |
| 3.3 | `08_cost_benefit` | BOM per pasang, unit economics, break-even, skenario ROI (pesimis/dasar/optimis) | Tabel cost-benefit |
| 3.4 | — | — | Roadmap (Gantt) |
| 4.2 | — | Pengakuan data sintetis, keterbatasan Kaggle (global, 2022, 2 variabel) | Limitations |

---

## 4. Harga ↔ material (bolak-balik)

1. **Tangga harga pasar (D2):** sebaran harga per brand, dibobot jumlah terjual. Lihat di pita harga mana volume menumpuk dan di mana kosong.
2. **Regresi hedonik:** `log(harga) ~ brand + material + fitur`, untuk melihat premi rupiah dari mesh, jenis foam, dan fitur ventilasi.
3. **Permintaan per fitur:** terjual/rating per fitur (D2) + prioritas IPA (D4).
4. **Van Westendorp** pada segmen target → rentang harga yang dapat diterima dan titik harga optimal.
5. **Keputusan:** kalau permintaan untuk material atau fitur lebih kuat, material jadi patokan dan harga = biaya bahan + premi hedonik, lalu dicek apakah masih masuk rentang Van Westendorp. Kalau sinyal harga lebih kuat, harga jadi patokan dan material dipilih yang muat di target COGS.
6. **COGS:** estimasi BOM (upper mesh, foam EVA/PU, outsole karet, insole ventilasi/gel, tenaga kerja, kemasan) dari referensi harga supplier.

---

## 5. Struktur folder

```
data/raw/          hasil scraping dan unduhan, tidak diubah
data/processed/    data bersih + kolom is_synthetic/source
notebooks/         01–08 seperti tabel di atas
figures/           grafik untuk laporan
drafts/            draf isi per subbab
```

## 6. Urutan kerja

1. D1 + D2 + D3 (tidak bergantung pada siapa pun)
2. 01, 02, 03, 04 → Bab I lengkap dengan data
3. D4 (seed dari D1–D3) + D5 → 05, 06 → Bab II
4. 07, 08 → Bab III
5. Executive summary + Bab IV
