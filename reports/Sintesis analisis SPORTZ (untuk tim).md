# SPORTZ — Sintesis Hasil Analisis Data
### Narasi lengkap untuk seluruh tim · Group 6 LA21 · Desember 2026

Dokumen ini menceritakan hasil seluruh analisis data proyek SPORTZ dari awal sampai akhir, dalam bahasa sehari-hari. Tidak perlu latar belakang teknis untuk membacanya. Setiap klaim punya angka dan sumbernya, setiap grafik dijelaskan cara membacanya, dan di bagian akhir kami jelaskan dengan jujur data mana yang asli, mana yang sintetis, dan apa batasannya.

---

## Gambaran besar

Ceritanya sederhana. Pasar sneakers Indonesia bernilai hampir Rp10 triliun dan sedang berubah arah: orang tidak lagi mencari "sneakers" sebagai barang gaya, melainkan "sepatu lari" — dan yang menarik, sepatu lari itu ternyata kebanyakan dipakai bukan untuk lari, melainkan untuk kerja, kuliah, dan aktivitas harian. Di sinilah masalahnya muncul. Orang Indonesia memakai sepatu sembilan sampai sebelas jam sehari di iklim yang panas dan lembap, dan tiga dari empat orang mengeluhkan hal yang sama: kaki gerah, sepatu bau, dan badan pegal. Kebutuhan itu nyata, besar, dan terukur — tetapi dari 769 produk yang kami telusuri di pasar, tidak ada satu pun yang menawarkan solusinya. Merek-merek besar sibuk bersaing di harga dan fitur standar, sementara merek premium tidak bermain di harga yang bisa dijangkau pekerja muda. Celah itulah yang diisi SPORTZ: sepatu dengan ventilasi nyata dan anti-bau, dijual Rp700 ribu, untuk komuter kantoran.

Bagian-bagian berikut menceritakan bagaimana kami sampai pada kesimpulan itu, langkah demi langkah.

---

# BAB I — Industri dan Pasar

## 1.1 Sub-industri kita: sepatu running yang dipakai harian

Pertanyaan pertama yang harus dijawab sebelum apa pun: apakah benar orang Indonesia memakai sepatu olahraga untuk kegiatan sehari-hari? Kalau tidak, seluruh konsep brand kita salah arah. Kami mencari jawabannya dari tiga sumber yang tidak saling berhubungan, dan ketiganya menjawab "ya".

Sumber pertama adalah minat pencarian. Dari data Google Trends Indonesia 2019–2026, pencarian "sepatu lari" dan "sepatu running" naik terus sementara pencarian "sneakers" justru turun.

![Minat pencarian sepatu di Indonesia, 2019–2026. Garis biru: sepatu lari + sepatu running. Garis hitam: sneakers.](figures/01_trends_kategori.png)

Grafik di atas menunjukkan pergeseran itu dengan jelas. Garis biru (pencarian sepatu lari dan running) menanjak terus sejak 2022 dan pada November 2024 untuk pertama kalinya menyalip garis hitam (sneakers). Sementara itu kategori lain seperti "sepatu olahraga" dan "sepatu kerja" justru datar atau menurun. Orang tidak kehilangan minat pada sepatu — minatnya berpindah ke sepatu lari.

Sumber kedua adalah cara brand menjual. Kami membaca deskripsi 255 sepatu running di situs resmi brand yang beredar di Indonesia, dan 38% di antaranya dipasarkan juga untuk pemakaian harian atau kasual. Ardiles bahkan memasarkan 85% sepatu running-nya sebagai sepatu harian. Brand sendiri sudah tahu sepatu ini tidak dipakai untuk lari saja.

Sumber ketiga, dan yang paling penting, adalah cara konsumen benar-benar memakainya. Dari 200 ulasan asli sepatu running, kami membaca konteks pemakaian yang disebutkan pembeli.

![Konteks pemakaian yang disebut dalam ulasan sepatu running. Batang biru: konteks non-olahraga.](figures/01_review_context.png)

Hasilnya: 75% ulasan menyebut pemakaian harian — jalan, kerja, berdiri lama — sementara hanya 55% yang menyebut olahraga. Dipecah lebih detail, 46% memakai murni untuk harian, 25% murni untuk olahraga, dan 30% keduanya. Perbedaan ini kami uji secara statistik dan hasilnya signifikan (kemungkinan muncul kebetulan di bawah 2%).

Dengan tiga bukti yang searah ini, sub-industri kita bukan lagi asumsi: **sports/running sneakers dual-use** — sepatu berteknologi lari yang dirancang juga untuk dipakai seharian.

## 1.2 Ukuran pasar dan arah trennya

Pasar sneakers Indonesia bernilai sekitar **Rp9,7 triliun pada 2025** dan diproyeksikan tumbuh sekitar 5,8% per tahun menjadi hampir **Rp13 triliun pada 2030**. Yang lebih penting dari ukurannya adalah arah pergerakannya: antara 2022 dan 2025, minat pencarian "sepatu lari" tumbuh 36,6% per tahun, sementara "sneakers" menyusut 18,6% per tahun. Ombaknya sedang bergerak ke arah kita.

Ada juga pola musiman yang berguna untuk perencanaan stok dan promosi.

![Minat pencarian relatif terhadap bulan Lebaran. Sumbu nol: bulan Lebaran.](figures/02_lebaran.png)

Karena Lebaran bergeser sekitar 11 hari setiap tahun, grafik ini menghitung minat relatif terhadap bulan Lebaran, bukan bulan kalender. Polanya konsisten: pencarian "running" (biru) anjlok sekitar sepertiga di bulan Lebaran — orang berhenti berolahraga — tetapi pencarian "sneakers" (hitam) justru naik. Orang berhenti lari, bukan berhenti belanja sepatu. Lonjakan kedua terjadi di Desember. Artinya momen belanja terbaik adalah menjelang Lebaran dan akhir tahun, dengan pesan yang bukan soal olahraga.

Terakhir, fitur yang dicari konsumen juga bergerak searah dengan cerita ini: pencarian "sepatu nyaman" naik 118% antara 2023 dan 2026, "sepatu empuk" naik 83%, "sepatu awet" 73%. Dan pencarian keluhan seperti "kaki bau" dan "kaki berkeringat" konsisten tinggi sepanjang periode — keluhan yang sama dengan yang kami temukan di survei.

## 1.3 Apa yang sebenarnya dikeluhkan konsumen

Bagian ini menjawab pertanyaan: kebutuhan apa yang belum terpenuhi? Kami menggabungkan tiga sumber bukti: survei 400 responden, ulasan produk asli, dan fitur yang ditawarkan 769 produk pesaing.

Dari survei, keluhannya jelas dan besar. Hampir separuh responden (49,5%) mengeluhkan kaki berkeringat dan gerah, 45% sepatu basah kena hujan, 42,5% sepatu bau, 41,8% pegal setelah seharian, dan 40,8% sol yang cepat aus. Kalau tiga keluhan yang berakar dari iklim tropis — gerah, bau, panas — digabung, **74,8% responden mengalami minimal satu di antaranya**. Tiga dari empat orang.

![Proporsi responden yang mengalami tiap keluhan, dengan rentang kepercayaan 95%.](figures/03_pain_points.png)

Tapi keluhan saja tidak cukup — orang bisa mengeluh soal hal yang sebenarnya tidak terlalu penting baginya. Karena itu setiap responden juga menilai dua hal untuk sepuluh atribut sepatu: seberapa penting atribut itu, dan seberapa puas mereka dengan sepatu yang dipakai sekarang. Selisih keduanya menunjukkan kebutuhan yang benar-benar belum terpenuhi.

![Peta Importance–Performance. Sumbu vertikal: seberapa penting. Sumbu horizontal: seberapa puas dengan sepatu sekarang. Titik besar dan merah = gap terbesar.](figures/03_ipa.png)

Cara membaca grafik ini: titik di kiri atas adalah atribut yang dianggap penting tapi kinerjanya mengecewakan — itulah prioritas. Dua titik paling menonjol adalah **anti-bau** (gap 1,34, terbesar dari sepuluh atribut) dan **sirkulasi udara/adem** (gap 1,02), diikuti kenyamanan empuk dan keawetan sol. Kenyamanan sendiri adalah atribut yang paling penting dari semuanya (4,5 dari 5). Sebaliknya, "desain bisa ke kantor" ada di posisi aman — pasar sudah cukup puas, jadi itu bukan unmet need utama seperti yang mungkin kita duga sebelumnya.

Ulasan produk asli memperkuat ini: kenyamanan adalah aspek yang paling banyak dibicarakan pembeli (63% ulasan). Satu catatan jujur: ulasan yang tersedia berasal dari pasar Amerika, jadi keluhan panas dan bau memang tidak menonjol di sana — iklimnya berbeda. Bukti keluhan gerah/bau untuk Indonesia datang dari survei kami, bukan dari ulasan itu, dan kami tidak mengklaim sebaliknya.

Lalu pertanyaan penutupnya: apakah pasar sudah menjawab kebutuhan ini? Kami memeriksa fitur yang diklaim 769 produk pesaing dari semua brand dan semua harga. Hasilnya mengejutkan: **fitur anti-bau ditawarkan oleh nol produk**. Bukan sedikit — nol. Tahan air pun hanya satu produk. Mesh yang "breathable" memang sudah umum di brand murah, jadi sekadar "adem" bukan klaim langka; yang benar-benar kosong adalah anti-bau dan kombinasi "adem + tidak bau" yang dibuktikan penting oleh konsumen.

Maka ada tiga kebutuhan yang tervalidasi kuat dari minimal dua sumber independen: **anti-bau, sirkulasi udara, dan kenyamanan dipakai seharian**.

## 1.4 dan 1.5 Peta kompetisi: semua orang berebut di tempat yang sama

Kalau brand-brand yang ada dijejerkan berdasarkan harga mediannya, terlihat tangga yang rapi: Ardiles di Rp490 ribu, 910 Nineten di Rp630 ribu, Reebok di Rp799 ribu, lalu lompatan jauh ke adidas di Rp1,5 juta dan Nike di Rp2,45 juta. Tidak ada satu pun produk Nike atau adidas di bawah Rp700 ribu.

![Tangga harga 769 produk dari 5 brand. Tiap titik adalah satu produk.](figures/04_tangga_harga.png)

Di balik tangga harga itu, kekuatan merek sedang bergeser. Top Brand Index Nike turun 44% antara 2022 dan 2026 (dari 21,6 ke 12,2), sementara Ardiles naik 37% (dari 8,7 ke 12,0). Data pencarian Google bercerita sama: adidas menyalip Nike sejak 2025, dan brand terjangkau seperti Ortuseight dan 910 tumbuh. Dua sumber independen ini bergerak searah (korelasinya 0,84), jadi ini sinyal nyata: konsumen Indonesia sedang berpaling dari ikon global yang mahal ke alternatif yang masuk akal harganya.

![Perbandingan Google Trends per merek (kiri) dan Top Brand Index (kanan).](figures/02_brand.png)

Sekarang pertanyaannya: masuk di harga berapa? Grafik berikut mempertemukan dua sisi pasar sekaligus.

![Atas: jumlah produk per pita harga. Bawah: harga yang benar-benar dibayar konsumen, dengan pita berwarna = rentang harga yang dianggap wajar tiap segmen.](figures/04_pita_harga.png)

Grafik atas menunjukkan penawaran — pita Rp500 ribu sampai 1 juta adalah yang paling sesak, berisi 332 dari 769 produk. Grafik bawah menunjukkan permintaan — daya beli responden menumpuk persis di bawah Rp1 juta. Kesimpulannya penting: **pita ini bukan celah kosong, melainkan medan tempur yang ramai**. Pendatang baru tidak bisa menang dengan harga murah, karena semua orang sudah murah di sana. Menang harus dengan sesuatu yang tidak dimiliki 332 produk lain.

Dan sesuatu itu ada. Ketika kami memetakan fitur yang ditawarkan tiap brand, polanya terlihat jelas.

![Peta fitur per brand. Panel kiri: dari deskripsi produk asli. Kolom ANTI-BAU kosong di semua brand.](figures/04_fitur_brand.png)

Semua brand bersaing di sumbu yang sama: harga dan jumlah fitur standar. Bayar lebih, dapat fitur lebih — semuanya berbaris rapi di garis itu, tidak ada yang keluar.

![Peta positioning: harga vs kekayaan fitur. Zona merah di atas: ruang kosong yang tidak dimainkan siapa pun.](figures/04_positioning.png)

Zona kosongnya adalah sumbu yang tidak dimainkan siapa pun: **anti-bau dan kontrol kelembapan yang nyata**. Inilah celahnya — bukan celah harga, melainkan celah fitur dan celah narasi. Brand premium bercerita soal performa atletik dan gaya; belum ada yang bercerita soal kenyamanan di iklim tropis yang bisa dibuktikan. Terakhir, soal kanal: 53% pembelian terakhir responden terjadi di marketplace, jadi masuk lewat marketplace dulu adalah jalan yang sesuai perilaku konsumen.

---

# BAB II — Masalah Bisnis, Konsep Brand, dan Segmen

## 2.1 Masalah bisnis

Dari semua temuan Bab I, masalah bisnisnya bisa dirumuskan dengan tajam. Pekerja di Indonesia memakai sepatu 9–11 jam per hari di iklim 30 °C dengan kelembapan 80%. Tiga dari empat mengalami gerah, bau, atau panas; dua dari lima mengalami pegal dan sol cepat aus. Kebutuhan yang mereka nilai paling penting — nyaman seharian, anti-bau, sirkulasi udara — justru yang paling mengecewakan di sepatu mereka sekarang, dan tidak satu pun dari 769 produk di pasar menawarkan solusi anti-bau. Brand lama tidak menjawab karena kompetisi terkunci di sumbu harga dan fitur standar, dan brand premium tidak turun ke harga yang terjangkau segmen ini.

## 2.2 Konsep brand: tervalidasi, dengan satu koreksi penting

Konsep awal tim — sepatu untuk pekerja kantoran 22–35 tahun dengan fitur "adem" — ternyata didukung data. Targetnya nyata, keluhannya terverifikasi, daya belinya terukur. Tetapi riset material kami membawa satu koreksi yang mengubah arah produk.

Rencana awal menyebut "cooling sensation gel". Bukti fisika mengatakan lain: pada 30 °C dan kelembapan 80%, satu-satunya cara mendinginkan kaki adalah **mengalirkan udara melalui sepatu**. Bahan pendingin seperti gel atau cool-touch hanya memberi rasa sejuk saat sentuhan pertama, lalu hilang — dan bahan PCM (phase-change material) bahkan tidak bisa bekerja di atas 30 °C karena kapsulnya tidak sempat membeku ulang. Lebih dari itu, studi menunjukkan laju ventilasi adalah penekan pertumbuhan bakteri paling kuat — jauh lebih kuat daripada suhu. Artinya ventilasi bukan cuma menjawab gerah, tapi juga menjawab bau. Satu keputusan desain menyelesaikan dua dari tiga unmet needs terbesar.

Maka konsepnya berdiri, dengan mesin yang berbeda: bukan sensasi dingin dari gel, melainkan **sirkulasi udara nyata yang bisa diuji di laboratorium**.

## 2.3 sampai 2.5 Clustering: cerita lengkapnya, termasuk bagian yang kurang nyaman

Bagian ini perlu diceritakan dengan jujur, karena menyangkut kredibilitas laporan di depan dosen.

Analisis cluster K-Means yang dikerjakan di RapidMiner kami periksa ulang dan **berhasil direplikasi persis** di Python — sampai ke detail file proses aslinya (k=3, seed 1992, normalisasi Z, logika filter), dan centroid serta ukuran klasternya identik dengan yang tertulis di laporan. Jadi secara teknis, pengerjaannya benar. Uji pemilihan jumlah klaster k=2 sampai k=8 — yang memang dijanjikan di Tabel 2.8 laporan — juga menunjukkan k=3 adalah pilihan paling masuk akal: "siku" grafik paling tajam di k=3, dan perbaikan kualitas terbesar terjadi saat berpindah dari 2 ke 3 klaster.

![Uji pemilihan k. Kiri: elbow. Tengah: kualitas klaster (silhouette) vs data acak. Kanan: Davies-Bouldin.](figures/05_pemilihan_k.png)

Tapi grafik yang sama juga menunjukkan kelemahannya. Lihat panel tengah: kualitas klaster data kita (garis biru) nyaris sama dengan data acak (garis abu-abu). Penyebabnya terlihat dari distribusi datanya sendiri.

![Sebaran data Kaggle: jumlah unit per transaksi (kiri) dan harga per unit (kanan).](figures/05_kaggle_distribusi.png)

Data penjualan asli biasanya miring — banyak transaksi kecil, sedikit yang besar. Data ini justru tersebar hampir merata, ciri khas dataset buatan, dan terkonfirmasi oleh uji statistik. Akibatnya, tiga klaster yang terbentuk bukanlah kelompok pembeli alami, melainkan **potongan rapi dari rentang harga dan kuantitas**: satu klaster beli banyak dengan harga menengah (Volume), satu beli mahal (Premium), satu beli sedikit dan murah (Hemat).

![Tiga klaster hasil replikasi. Sumbu horizontal: harga per unit. Sumbu vertikal: jumlah unit.](figures/05_scatter_klaster.png)

Ada dua temuan pendukung yang memperkuat sikap hati-hati ini. Pertama, gender, negara, dan brand tidak berbeda antar klaster — jadi klaster tidak bisa bercerita soal *siapa* pembelinya, hanya *berapa banyak* dan *semahal apa* mereka beli. Kedua, 26% baris yang masuk analisis ternyata bukan sepatu (hoodie, topi, kaos ikut terfilter). Ditambah fakta bahwa data ini berasal dari transaksi global dalam dolar, bukan Indonesia dalam rupiah, klaster ini tidak bisa dipakai untuk menyimpulkan "segmen premium adalah yang terbesar, maka posisi kita premium" — padahal konsep brand kita justru sepatu harian yang terjangkau, dan data pasar menunjukkan merek terjangkau yang sedang naik.

Sikap kita di laporan: klaster tetap dipakai, tapi sebagai **tiga arketipe perilaku beli** — bukan sebagai klaim bahwa data "menemukan" tiga segmen pasar.

## 2.6 Lalu siapa sebenarnya konsumen kita?

Karena data Kaggle tidak mengandung demografi, kami memetakan 400 responden survei Indonesia ke tiga arketipe tadi berdasarkan posisi relatif mereka pada dua sumbu yang sama: berapa pasang dibeli per tahun, dan berapa harga per pasang. Hasilnya, ketiga arketipe semuanya terisi dengan porsi yang wajar: Hemat 48%, Premium 26%, Volume 26%.

![Pemetaan 400 responden ke tiga arketipe. Sumbu horizontal: harga sepatu terakhir. Sumbu vertikal: pasang per tahun.](figures/06_peta_segmen.png)

Yang penting, ketika diprofilkan, ketiganya ternyata benar-benar berbeda orangnya — sesuatu yang tidak bisa diberikan data Kaggle. Segmen **Hemat** adalah pekerja lapangan, ojol, dan mahasiswa: berpendapatan median Rp3,6 juta per bulan, membeli satu pasang setahun seharga Rp425 ribu, dan paling menderita soal sol cepat aus dan pegal karena paling lama berdiri dan berjalan. Segmen **Premium** adalah komuter kantoran dan pelari hobi: pendapatan median Rp10,6 juta, terakhir membeli sepatu Rp1,4 juta, dan menganggap wajar harga Rp788 ribu sampai Rp1,4 juta. Segmen **Volume** di tengah-tengah: banyak mahasiswa dan first-jobber, tiga pasang setahun di harga Rp600 ribu.

![Keluhan per arketipe. Keluhan gerah dan bau tinggi di ketiga segmen.](figures/06_profil_pain.png)

Grafik keluhan di atas membawa pesan strategis: kaki berkeringat dan sepatu bau tinggi di *ketiga* arketipe tanpa kecuali — sekitar 40–54% di mana-mana. Masalah yang mau kita selesaikan bukan masalah satu kelompok kecil, melainkan masalah lintas segmen.

**Segmen target yang kami rekomendasikan adalah komuter kantoran.** Alasannya berlapis: keluhan mereka paling lengkap (gerah, bau, pegal, plus "sepatu terlalu sporty untuk kantor"), mereka memakai sepatu paling lama (sekitar 10 jam per hari), daya belinya cocok dengan pita produk baru, dan mereka terbiasa berbelanja di marketplace. Dari segi arketipe, mereka beririsan dengan segmen Premium — segmen dengan daya beli tertinggi.

---

# BAB III — Produk, Harga, dan Kelayakan Bisnis

## 3.1 Spesifikasi produk: diputuskan oleh bukti, bukan selera

Harga dan material diputuskan bolak-balik dengan satu aturan sederhana: kalau sinyal fitur lebih kuat dari sinyal harga, spesifikasi jadi patokan dan harga menyesuaikan; kalau sebaliknya, harga jadi patokan. Di kasus ini sinyal fitur menang telak — gap kebutuhan anti-bau adalah yang terbesar, penawarannya nol di pasar, dan konsumen terbukti bersedia membayar tambahan untuk fitur-fitur ini. Maka spesifikasi dulu, harga kemudian.

Spesifikasi yang diputuskan semuanya punya dasar bukti. Upper memakai **mesh terbuka yang luas di punggung kaki dan jari**, karena 70% keringat kaki keluar dari punggung kaki dan upper terbuka terbukti menurunkan suhu dalam sepatu 1,2 °C serta kelembapan 8 poin dalam uji lab. Jalur udara dibuat lewat **footbed berlubang dan ventilasi samping di atas garis cipratan air**, supaya ventilasi tetap bekerja secara pasif bahkan saat pemakai diam berdiri di KRL — pompa bervalve sengaja ditolak karena menambah biaya dan titik rawan rusak. Insole dibuat **lepas-pasang, cepat kering, dan diberi perlakuan anti-bau**, menjawab gap kebutuhan terbesar sekaligus memungkinkan kebiasaan higienis seperti menjemur insole. Tiga hal justru ditolak: gel pendingin dan PCM (hanya efek sentuhan pertama, tidak bekerja di iklim kita), membran anti-air (memerangkap panas, bertentangan dengan tujuan utama), dan janji "tidak pernah basah". Untuk Indonesia, janji yang jujur dan bisa dibuktikan adalah "**cepat kering setelah hujan**".

Dan janji itu akan dibuktikan, bukan sekadar diklaim: setiap model dilengkapi kartu hasil uji lab — abrasi sol, kekuatan lem, ventilasi — yang bisa diakses konsumen. Di pasar yang tidak punya satu pun produk anti-bau, kemampuan membuktikan klaim adalah keunggulan yang paling sulit ditiru.

## 3.2 Harga: Rp700.000

Berapa konsumen bersedia membayar? Kami memakai metode Van Westendorp — empat pertanyaan harga kepada segmen komuter kantoran (mulai harga berapa sepatu terasa terlalu murah sampai dicurigai, terasa murah, terasa mahal, sampai terlalu mahal).

![Kurva Van Westendorp segmen komuter kantoran.](figures/07_vw.png)

Titik-titik temu keempat kurva memberi jawabannya. Di bawah **Rp550 ribu**, produk mulai dicurigai murahan. Di atas **Rp775 ribu**, mulai dianggap kemahalan. Dan titik harga yang paling banyak dianggap wajar jatuh di **Rp700 ribu**. Maka harga rekomendasi kami adalah **Rp700.000**.

Harga ini lolos semua cek silang. Ia berada di dalam rentang yang diterima konsumen. Ia duduk manis di antara Reebok (median Rp799 ribu) dan jauh di bawah adidas (Rp1,5 juta), tepat di pita tempat segmen target biasa belanja — tetapi dengan diferensiasi yang tidak dimiliki 332 produk lain di pita itu. Dan ia masuk akal dari sisi biaya, seperti dihitung di bagian berikutnya.

Apakah konsumen benar-benar menghargai fitur-fitur ini? Dua bukti mengatakan ya.

![Kiri: tambahan harga yang bersedia dibayar per fitur. Kanan: fitur yang penjualannya melebihi share listing-nya.](figures/07_wtp.png)

Komuter kantoran bersedia membayar tambahan Rp87,5 ribu untuk insole anti-bau dan Rp80 ribu untuk mesh breathable — dan bahkan Rp117,5 ribu untuk desain yang rapi dipakai ke kantor. Di sisi penjualan nyata (data Ardiles, satu-satunya brand dengan data terjual), produk ber-foam premium terjual 1,23 kali lebih besar dari share listing-nya. Bukti ketiga datang dari regresi hedonik — teknik yang mengukur berapa premi harga yang dibawa tiap fitur setelah mengendalikan merek.

![Premi harga per fitur, setelah mengendalikan merek. Biru: signifikan secara statistik.](figures/07_hedonic.png)

Hasilnya sekaligus peringatan: foam premium membawa premi +72%, tetapi fitur yang sudah umum seperti mesh justru tidak membawa premi sama sekali — karena semua orang sudah punya. Diferensiasi hanya bernilai kalau fiturnya langka. Anti-bau adalah yang paling langka: nol dari 769 produk.

## 3.3 Hitung-hitungan bisnis: layak di atas kertas, dengan catatan besar

Bagian ini harus dibaca dengan satu catatan di kepala: **semua angkanya ilustratif** — struktur biayanya mengacu pada referensi industri dan asumsi yang tertulis jelas, dan harus diganti dengan penawaran pabrik sungguhan sebelum dipakai mengambil keputusan.

Dengan spesifikasi penuh (mesh berventilasi, insole anti-bau, outsole beruji abrasi), modal satu pasang sepatu diperkirakan **Rp245 ribu** — masih di dalam rentang referensi Rp180–280 ribu untuk sneaker buatan Indonesia. Dari harga jual Rp700 ribu, setelah dipotong komisi marketplace (asumsi 8%), subsidi ongkir, dan cadangan garansi, tersisa **sekitar Rp377 ribu per pasang, atau 54% dari harga jual**. Biaya tetap awal — cetakan, uji lab, branding, legal — diperkirakan Rp120 juta.

![Laba operasional per bulan pada tiap volume penjualan.](figures/08_breakeven.png)

Grafik di atas menunjukkan bahwa titik impasnya rendah: sekitar 63 pasang per bulan sudah cukup menutup biaya operasional dan marketing, dan 318 pasang menutup seluruh biaya tetap proyek. Pada tiga skenario volume, tahun pertama menghasilkan laba Rp127 juta (pesimis, 150 pasang/bulan), Rp838 juta (dasar, 400 pasang/bulan), sampai Rp1,98 miliar (optimis, 800 pasang/bulan). Hasilnya juga tahan uji: ketika biaya dinaikkan 20%, harga diturunkan 10%, komisi dinaikkan, atau volume dipangkas 25%, bisnisnya tetap laba. Titik kritisnya bukan margin — melainkan volume penjualan. Di bawah sekitar 200 pasang per bulan, proyek tidak mengembalikan modal dalam tahun pertama.

Sebelum angka ini difinalkan di laporan, empat hal wajib divalidasi: penawaran harga pabrik (OEM) yang nyata, tarif resmi marketplace saat peluncuran, biaya uji lab sesungguhnya, dan bukti volume lewat pre-order atau survei riil.

---

# Keterbatasan dan kejujuran data

Bagian ini penting, dan kami menuliskannya terbuka karena justru di sinilah kredibilitas laporan dipertaruhkan.

Pertama, **data asli** yang dipakai: Google Trends 2019–2026, katalog 769 produk dari situs resmi brand, 200 ulasan produk, Top Brand Index, angka publik Statista dan BPS, serta dataset Kaggle. Kedua, **data semi-sintetis**: survei 400 responden. Distribusinya dikalibrasi ke data asli (BPS, hasil scraping, riset publik), tetapi respons individualnya dihasilkan komputer. Pola antar-segmen dari survei ini wajib diuji ulang dengan survei riil sebelum keputusan bisnis final. Ketiga, **klaster Kaggle lemah** seperti dijelaskan di Bab II: ia dipakai sebagai arketipe, bukan klaim temuan segmen alami, dan datanya global (dolar, 2022), bukan Indonesia. Keempat, **angka Bab III ilustratif** — seluruh asumsinya tertulis dan siap diganti angka nyata. Kelima, fitur produk Nike dan adidas di katalog sebagian dilengkapi dengan aturan lini produk, bukan deskripsi asli; karena itu analisis premi fitur hanya memakai produk dengan deskripsi asli.

---

# Lampiran: di mana tiap angka bisa dicek

Setiap bab di atas bersumber pada satu notebook analisis yang bisa dijalankan ulang, dengan grafik di folder `figures/` dan ringkasan angka di `data/results/`:

| Analisis | Notebook | Grafik |
|---|---|---|
| Validasi sub-industri (1.1) | `notebooks/01_scope_validation.ipynb` | `01_trends_kategori`, `01_review_context` |
| Pasar & tren (1.2) | `notebooks/02_market_trends.ipynb` | `02_brand`, `02_lebaran` |
| Unmet needs (1.3) | `notebooks/03_customer_needs.ipynb` | `03_ipa`, `03_pain_points`, `03_review_aspects` |
| Kompetisi (1.4–1.5) | `notebooks/04_competitive_map.ipynb` | `04_positioning`, `04_pita_harga`, `04_tangga_harga`, `04_fitur_brand` |
| Validasi klaster (2.3–2.5) | `notebooks/05_cluster_validation.ipynb` | `05_pemilihan_k`, `05_scatter_klaster`, `05_kaggle_distribusi` |
| Segmen (2.6) | `notebooks/06_segment_profiling.ipynb` | `06_peta_segmen`, `06_profil_pain` |
| Harga & material (3.1–3.2) | `notebooks/07_pricing_material.ipynb` | `07_vw`, `07_wtp`, `07_hedonic` |
| Cost-benefit (3.3) | `notebooks/08_cost_benefit.ipynb` | `08_breakeven` |
