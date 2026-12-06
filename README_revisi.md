# Bike Sharing Data Analysis

## Deskripsi Proyek

Proyek ini menganalisis data penyewaan sepeda (*Bike Sharing*) selama periode 2011–2012. Analisis dilakukan untuk memahami pola jumlah penyewaan berdasarkan jam, jenis hari, musim, kondisi cuaca, dan jenis pengguna. Hasil analisis diharapkan dapat memberikan gambaran mengenai pola permintaan sebagai bahan pertimbangan dalam perencanaan operasional layanan penyewaan sepeda.

Proyek menggunakan dataset harian (`day.csv`) dan dataset per jam (`hour.csv`). Selain notebook analisis, proyek ini menyediakan dashboard interaktif sederhana menggunakan Streamlit.

## Pertanyaan Bisnis

1. Bagaimana perbedaan rata-rata jumlah penyewaan sepeda berdasarkan jam antara hari kerja dan hari libur/akhir pekan, serta kapan waktu puncak penyewaan terjadi?
2. Bagaimana perbedaan rata-rata jumlah penyewaan sepeda pada setiap musim, dan musim mana yang menghasilkan jumlah penyewaan tertinggi?
3. Bagaimana hubungan kondisi cuaca dengan rata-rata jumlah penyewaan sepeda, dan kondisi cuaca mana yang memiliki tingkat penyewaan tertinggi?

## Dataset

Dataset yang digunakan:

- `data/day.csv`: data penyewaan sepeda yang diagregasi per hari (731 baris dan 16 kolom).
- `data/hour.csv`: data penyewaan sepeda yang diagregasi per jam (17.379 baris dan 17 kolom).

Kedua dataset mencakup periode 1 Januari 2011 sampai 31 Desember 2012. Kolom `cnt` menunjukkan total penyewaan, yaitu penjumlahan dari `casual` dan `registered`.

## Proses Analisis

Tahapan analisis dalam notebook meliputi:

1. **Gathering Data** — memuat dataset harian dan per jam.
2. **Assessing Data** — memeriksa struktur dan tipe data, missing values, data duplikat, statistik deskriptif, rentang tanggal, serta konsistensi nilai total penyewaan.
3. **Cleaning Data** — mengubah kolom `dteday` menjadi tipe datetime dan memvalidasi kembali kualitas data. Nilai outlier tidak dihapus secara otomatis karena masih dapat merepresentasikan variasi permintaan yang sebenarnya.
4. **Exploratory Data Analysis (EDA)** — mengeksplorasi pola penyewaan berdasarkan jam dan jenis hari, musim, serta kondisi cuaca.
5. **Visualization & Explanatory Analysis** — menyajikan hasil eksplorasi melalui grafik dan penjelasan.
6. **Analisis Lanjutan** — membandingkan jumlah dan persentase penyewaan dari pengguna Registered dan Casual.

## Ringkasan Hasil Analisis

Berdasarkan hasil analisis pada dataset:

- Pada hari kerja, rata-rata penyewaan tertinggi terjadi sekitar pukul 17.00, yaitu 525,29 penyewaan.
- Pada hari libur/akhir pekan, rata-rata penyewaan tertinggi terjadi sekitar pukul 13.00, yaitu 372,73 penyewaan.
- Musim Fall memiliki rata-rata penyewaan tertinggi, yaitu 5.644,30, sedangkan Spring memiliki rata-rata terendah, yaitu 2.604,13.
- Kondisi cuaca Clear memiliki rata-rata penyewaan tertinggi, yaitu 4.876,79. Kondisi Light Rain/Snow memiliki rata-rata terendah, yaitu 1.803,29.
- Pengguna Registered menghasilkan 2.672.662 penyewaan (sekitar 81,17%), sedangkan pengguna Casual menghasilkan 620.017 penyewaan (sekitar 18,83%).

## Rekomendasi

- Mengoptimalkan ketersediaan sepeda pada jam dengan permintaan tinggi, terutama sekitar pukul 17.00 pada hari kerja dan pukul 13.00 pada hari libur/akhir pekan.
- Menyesuaikan alokasi armada dan perencanaan operasional berdasarkan pola permintaan musiman.
- Mempertimbangkan kondisi cuaca dalam perencanaan operasional dan komunikasi layanan.
- Mengembangkan strategi untuk mendorong pengguna Casual agar menggunakan layanan secara berulang atau beralih menjadi pengguna Registered.

## Dashboard

Dashboard interaktif dibuat menggunakan Streamlit dan menampilkan ringkasan penyewaan, pola penyewaan berdasarkan jam dan jenis hari, musim, kondisi cuaca, serta beberapa *business insights*.

**URL Dashboard:**  
https://bike-sharing-data-analytics-egruzem5nihjvja73vfazj.streamlit.app

## Struktur Direktori

```text
submission/
├── dashboard/
│   ├── dashboard.py
│   ├── main_data.csv
│   └── hour_data.csv
├── data/
│   ├── day.csv
│   └── hour.csv
├── notebook.ipynb
├── README.md
├── requirements.txt
└── url.txt
```

Pastikan nama file dan struktur folder pada repositori sesuai dengan struktur proyek yang sebenarnya. File `main_data.csv` dan `hour_data.csv` merupakan dataset hasil persiapan yang digunakan oleh dashboard, sedangkan `day.csv` dan `hour.csv` merupakan dataset sumber untuk notebook.

## Instalasi dan Cara Menjalankan Proyek

### 1. Clone repositori

```bash
git clone https://github.com/mradityarizqullah/bike-sharing-data-analytics.git
cd bike-sharing-data-analytics
```

### 2. Buat dan aktifkan virtual environment (opsional, disarankan)

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instal library

```bash
pip install -r requirements.txt
```

### 4. Jalankan dashboard Streamlit

Dari direktori utama repositori, jalankan:

```bash
streamlit run dashboard/dashboard.py
```

Dashboard akan terbuka melalui alamat lokal yang ditampilkan di terminal oleh Streamlit. Pastikan file `main_data.csv` dan `hour_data.csv` berada di folder `dashboard/`, satu folder dengan `dashboard.py`.

### 5. Menjalankan notebook

Buka `notebook.ipynb` menggunakan Jupyter Notebook atau Google Colab. Pastikan dataset `day.csv` dan `hour.csv` tersedia pada lokasi yang sesuai dengan path yang digunakan di notebook.

## Tools dan Library

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Jupyter Notebook / Google Colab

## Author

**M. Raditya Rizqullah**  
Telkom University
