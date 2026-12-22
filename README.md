# Praktikum RPL 10 — Kolaborasi Git & MLOps Dasar

Proyek ini mengikuti Modul Praktikum 10 Rekayasa Perangkat Lunak (SSD1030).

## Isi proyek

```text
Praktik_MLOps_Streamlit/
├── 1_latih_model.py
├── app.py
├── catatan_tim.txt
├── model_kelulusan.pkl
├── requirements.txt
└── README.md
```

## Tahap 1 — Simulasi Git Merge Conflict

File `catatan_tim.txt` berisi hasil akhir penggabungan sesuai modul:

```text
# UI: Streamlit & Model: Random Forest
```

Untuk mempraktikkan konflik dari awal pada repositori Git baru, jalankan perintah berikut satu per satu di terminal:

```bash
git init
echo "# Proyek Kelulusan" > catatan_tim.txt
git add catatan_tim.txt
git commit -m "Commit awal"

git checkout -b fitur-model
echo "# Model: Random Forest" > catatan_tim.txt
git commit -am "Tambah Random Forest"

git checkout -b main
echo "# UI: Streamlit" > catatan_tim.txt
git commit -am "Tambah Streamlit"

git merge fitur-model
```

Jika Git membuat konflik, edit `catatan_tim.txt` menjadi:

```text
# UI: Streamlit & Model: Random Forest
```

Lalu selesaikan:

```bash
git add catatan_tim.txt
git commit -m "Resolve conflict"
```

Catatan: Jika Git sudah memiliki branch `main`, gunakan `git checkout main` pada langkah kembali ke branch utama, sesuai keadaan repositori.

## Tahap 2 — Instalasi dan pelatihan model

Buka terminal pada folder proyek.

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python 1_latih_model.py
```

Jika perintah `py` tidak tersedia, gunakan `python`.

Script akan membuat file `model_kelulusan.pkl`.

## Tahap 3 — Menjalankan aplikasi

Setelah file model berhasil dibuat, jalankan:

```bash
streamlit run app.py
```

Aplikasi akan membuka form input IPK dan total SKS. Klik **Prediksi Kelulusan** untuk melihat hasil dari model.

## Dataset praktikum

Data latih mengikuti modul:

| IPK | Total SKS | Label |
|---:|---:|---:|
| 3.5 | 144 | 1 |
| 2.0 | 100 | 0 |
| 3.2 | 140 | 1 |
| 2.5 | 110 | 0 |
| 3.8 | 150 | 1 |

Label `1` berarti Lulus dan label `0` berarti Tidak Lulus.

**Catatan penting:** Dataset hanya terdiri dari lima baris sesuai contoh modul. Model ini dibuat untuk demonstrasi alur MLOps dasar, bukan untuk penilaian kelulusan mahasiswa secara nyata. Hasil Decision Tree juga tidak harus sama dengan aturan ambang IPK/SKS dari Praktikum 9.
