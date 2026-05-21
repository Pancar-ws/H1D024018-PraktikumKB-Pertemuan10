# Laporan Praktikum 10 - Algoritma Genetika untuk Knapsack Problem

## Deskripsi Umum
Program ini mengimplementasikan **Algoritma Genetika (Genetic Algorithm)** untuk menyelesaikan **Knapsack Problem** (masalah penyeleksian barang). Algoritma ini adalah metode heuristic yang terinspirasi dari mekanisme evolusi dan seleksi alam untuk mencari solusi optimal atau mendekati optimal dari permasalahan optimasi.

---

## Struktur Program

### 1. Kelas `GeneticAlgorithmKnapsack`
Kelas utama yang mengimplementasikan algoritma genetika dengan komponen-komponen berikut:

#### Atribut:
- **`nim`**: Nomor Identitas Mahasiswa (digunakan untuk menentukan metode GA)
- **`max_weight`**: Kapasitas maksimal gudang (knapsack)
- **`profits`**: List keuntungan setiap barang
- **`weights`**: List berat/ukuran setiap barang
- **`pop_size`**: Ukuran populasi (default: 10)
- **`generations`**: Jumlah generasi evolusi (default: 50)
- **`mut_rate`**: Tingkat mutasi (default: 0.1)

#### Method:

**`determine_methods()`**
- Menentukan metode GA berdasarkan digit terakhir NIM
- **Seleksi**: RWS (Roulette Wheel Selection) untuk digit ke-2 NIM genap, TS (Tournament Selection) untuk ganjil
- **Crossover**: One Point, Two Point, atau Uniform berdasarkan digit terakhir NIM
- **Mutasi**: Swap, Inversion, atau Uniform berdasarkan jumlah dua digit terakhir NIM

**`fitness(chromosome)`**
- Menghitung nilai fitness (keuntungan total)
- Menerapkan penalti jika total berat melebihi kapasitas gudang (mengembalikan 0)
- Return: keuntungan total jika valid, 0 jika tidak

**`selection(population, fitnesses)`**
- **RWS (Roulette Wheel Selection)**: Memilih individu dengan probabilitas proporsional terhadap fitness-nya
- **TS (Tournament Selection)**: Memilih winner dari k individu yang dipilih random
- Return: individu terpilih untuk menjadi parent

**`crossover(p1, p2)`**
Menghasilkan dua offspring dari dua parent:
- **One Point Crossover**: Memotong di satu titik, menukar bagian setelah titik
- **Two Point Crossover**: Memotong di dua titik, menukar bagian tengah
- **Uniform Crossover**: Setiap gen dipilih random dari parent dengan probabilitas 0.5

**`mutation(chromosome)`**
- Melakukan mutasi dengan probabilitas `mut_rate`
- **Swap Mutation**: Menukar dua gen yang dipilih random
- **Inversion Mutation**: Membalik urutan gen dalam rentang random
- **Uniform Mutation**: Setiap gen di-flip dengan probabilitas 0.5

**`run()`**
- Menjalankan algoritma genetika untuk jumlah generasi yang ditentukan
- **Langkah**:
  1. Inisialisasi populasi random (bit string 0 dan 1)
  2. Evaluasi fitness setiap individu
  3. Untuk tiap generasi, lakukan:
     - Seleksi dua parent
     - Crossover untuk menghasilkan offspring
     - Mutasi offspring
     - Ganti populasi dengan generasi baru
  4. Return: solusi terbaik, fitness terbaik, dan history perkembangan

---

## Penjelasan Algoritma

### Knapsack Problem
Masalah klasik optimasi kombinatorial dimana kita perlu memilih subset barang dengan:
- Memaksimalkan total **keuntungan** barang yang dipilih
- Memastikan total **berat** tidak melebihi kapasitas gudang

### Representasi Solusi
Setiap solusi diwakili oleh **chromosome** (string bit) berukuran n:
- Bit 1: Barang diambil
- Bit 0: Barang tidak diambil

Contoh: `[1, 0, 1, 1, 0]` berarti barang ke-1, 3, 4 diambil

### Mekanisme Evolusi
1. **Inisialisasi**: Buat populasi random
2. **Evaluasi**: Hitung fitness setiap individu
3. **Seleksi**: Pilih individu terbaik sebagai parent (sesuai metode)
4. **Crossover**: Kombinasikan gen parent untuk offspring baru
5. **Mutasi**: Ubah beberapa gen secara random
6. **Generasi Baru**: Ganti populasi dengan offspring
7. **Repeat** hingga jumlah generasi maksimal

---

## Interface GUI (Tkinter)

Program menyediakan GUI interaktif dengan komponen:

### Input Fields:
1. **NIM**: Nomor Identitas Mahasiswa (untuk menentukan metode GA)
2. **Ukuran Maksimal Gudang**: Kapasitas knapsack
3. **Keuntungan Barang**: List keuntungan, dipisah koma (Contoh: 10, 20, 15, 30, 25)
4. **Ukuran Barang**: List berat barang, dipisah koma (Contoh: 5, 10, 3, 8, 12)

### Tombol:
- **JALANKAN ALGORITMA**: Menjalankan GA dan menampilkan hasil

### Output:
- **Text Area Hasil**: Menampilkan:
  - NIM
  - Metode Seleksi, Crossover, Mutasi yang digunakan
  - Kromosom terbaik (solusi optimal)
  - Indeks barang terpilih
  - Total keuntungan maksimal
  - Total berat barang yang digunakan vs kapasitas

- **Grafik Matplotlib**: Visualisasi perkembangan keuntungan terbaik setiap generasi

---

## Cara Menjalankan

### Prerequisites:
```bash
pip install tkinter matplotlib numpy
```

### Eksekusi:
```bash
python main.py
```

### Contoh Input:
- **NIM**: H1D024018
- **Ukuran Maksimal Gudang**: 20
- **Keuntungan Barang**: 10, 20, 15, 30, 25
- **Ukuran Barang**: 5, 10, 3, 8, 12

### Expected Output:
Program akan menampilkan:
1. Solusi terbaik (chromosome)
2. Barang mana saja yang dipilih (indeks)
3. Total keuntungan maksimal yang dicapai
4. Total berat vs kapasitas yang digunakan
5. Grafik perkembangan fitness tiap generasi

---

## Alur Program

```
┌─────────────────────────────────┐
│   Jalankan GUI (run_gui)        │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│   Input: NIM, Kapasitas,        │
│   Keuntungan, Berat             │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│   Buat Instansi GA Knapsack     │
│   determine_methods() dipanggil  │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│   run() - Jalankan GA:          │
│   - Inisialisasi populasi       │
│   - Looping generations         │
│   - Seleksi → Crossover → Mutasi│
│   - Evaluasi fitness            │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│   Tampilkan Hasil & Grafik      │
└─────────────────────────────────┘
```

---

## Parameter GA

| Parameter | Default | Penjelasan |
|-----------|---------|-----------|
| `pop_size` | 10 | Jumlah individu dalam satu populasi |
| `generations` | 50 | Jumlah iterasi evolusi |
| `mut_rate` | 0.1 | Probabilitas mutasi (10%) |

---

## Penentuan Metode Berdasarkan NIM

### Contoh NIM: H1D024018 → Digit terakhir: 1, 8

**Digit ke-2 dari belakang (8) → GENAP:**
- Seleksi: **RWS** (Roulette Wheel Selection)

**Digit terakhir (8) → Tidak ada 0,3,6,9 dan bukan 1,4,7:**
- Crossover: **Uniform Crossover**

**Jumlah dua digit: (1+8) % 10 = 9:**
- Mutasi: **Swap**

---