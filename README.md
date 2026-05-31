# README

## Judul Penelitian

**Dampak Peristiwa Kalender Sosial-Ekonomi terhadap Throughput Konsensus Ethereum: Sebuah Analisis Statistik Anomali**

---

## Deskripsi Penelitian

Penelitian ini bertujuan untuk menganalisis pengaruh peristiwa sosial-ekonomi terhadap performa jaringan Ethereum selama tahun 2025. Data blockchain Ethereum diperoleh dari Google BigQuery dan digabungkan dengan kalender sosial-ekonomi yang berisi berbagai event seperti Payday, Shopping Event, dan Major Holiday.

Penelitian menggunakan pendekatan Data Fusion untuk mengintegrasikan kedua sumber data, kemudian dilakukan analisis statistik untuk mengetahui apakah event sosial-ekonomi memiliki pengaruh terhadap performa jaringan Ethereum yang diukur menggunakan block utilization rate dan gas fee.

---

## Tahapan Pengerjaan

### Minggu 1 – Pengumpulan Dataset Ethereum

Kegiatan:

* Mempelajari Product Requirements Document (PRD).
* Memahami struktur dataset blockchain Ethereum.
* Mengakses Google BigQuery.
* Mengambil data Ethereum tahun 2025.
* Mengekspor data ke format CSV.

Output:

* `ethereum_daily_2025.csv`

---

### Minggu 2 – Penyusunan Kalender Sosial-Ekonomi

Kegiatan:

* Membuat kalender sosial-ekonomi tahun 2025.
* Menentukan kategori event:

  * Normal
  * Payday
  * Shopping Event
  * Major Holiday
* Mengisi 365 hari pada kalender.

Output:

* `kalender_sosial_2025.xlsx`

---

### Minggu 3 – Data Fusion

Kegiatan:

* Memuat dataset Ethereum dan kalender sosial.
* Melakukan proses merge menggunakan Python Pandas.
* Membersihkan data dan mengisi nilai kosong.
* Membentuk dataset akhir.

Output:

* `dataset_final_ethereum_sosial.csv`

---

### Minggu 4 – Analisis Statistik

Kegiatan:

* Shapiro-Wilk Test
* Independent T-Test
* One-Way ANOVA
* Mann-Whitney U Test
* Cohen's d
* Analisis Congestion Premium

Hasil:

| Uji Statistik  |  p-value |
| -------------- | -------: |
| Shapiro-Wilk   | 0.000749 |
| T-Test         |   0.6795 |
| ANOVA          |   0.8113 |
| Mann-Whitney U |   0.4484 |

Nilai Cohen's d:

* 0.0497 (Efek sangat kecil)

Congestion Premium:

| Kategori       |  Premium |
| -------------- | -------: |
| Payday         |  -40.54% |
| Shopping Event |  -92.37% |
| Major Holiday  | +292.30% |

Output:

* `hasil_uji_statistik_minggu4.xlsx`

---

### Minggu 5 – Visualisasi dan Draft Paper

Kegiatan:

* Membuat Boxplot Comparison.
* Membuat Annotated Time Series.
* Membuat Bar Chart Congestion Premium.
* Menyusun draft paper penelitian.

Output:

* `boxplot_event_comparison.png`
* `timeseries_annotated.png`
* `congestion_premium.png`
* `draft_paper.docx`

---

## Tools dan Library

### Platform

* Google BigQuery
* Python 3
* Microsoft Excel

### Library Python

* Pandas
* NumPy
* SciPy
* Matplotlib
* Seaborn
* OpenPyXL

Install library:

```bash
pip install pandas numpy scipy matplotlib seaborn openpyxl
```

---

## Struktur Folder

```text
project/
│
├── ethereum_daily_2025.csv
├── kalender_sosial_2025.xlsx
├── dataset_final_ethereum_sosial.csv
├── merge_dataset.py
├── minggu4_statistik.py
├── visualisasi.py
│
├── hasil_uji_statistik_minggu4.xlsx
│
├── boxplot_event_comparison.png
├── timeseries_annotated.png
├── congestion_premium.png
│
├── draft_paper.docx
└── README.md
```

---

## Kesimpulan Singkat

Berdasarkan hasil penelitian, tidak ditemukan bukti statistik yang cukup untuk menyatakan bahwa event sosial-ekonomi memiliki pengaruh signifikan terhadap block utilization rate Ethereum selama tahun 2025. Namun demikian, kategori Major Holiday menunjukkan peningkatan rata-rata gas fee yang cukup tinggi dibandingkan hari normal berdasarkan analisis Congestion Premium.
