import random

# =========================================================
# NAMA : Muhammad Yusuf
# NIM  : 2300018316
# =========================================================

# =========================================================
# 1. DATA PRODUK (DARI KATALOG PROMO SOAL)
# =========================================================
daftar_barang = [
    {"nama": "Vidoran Xmart 5+ (700g)",   "harga": 49400},
    {"nama": "Vidoran Xmart 1+ (125g)",   "harga": 10900},
    {"nama": "Bear Brand 189ml",          "harga": 9900},
    {"nama": "Indomie Hype Abis (2pcs)",  "harga": 5900},
    {"nama": "Richeese Nabati (2pcs)",    "harga": 10000},
    {"nama": "Herbakof 100ml",            "harga": 20000},
    {"nama": "So Fresh Minyak Angin",     "harga": 12500},
    {"nama": "SoSoft Deterjen Cair",      "harga": 16500},
    {"nama": "Bagus Fresh 99",            "harga": 10900},
    {"nama": "Bebek Pembersih Kloset",    "harga": 19900},
    {"nama": "Plossa Minyak Angin",       "harga": 14900},
    {"nama": "SpongeBob Figure",          "harga": 29900},
    {"nama": "Gabby's Dollhouse",         "harga": 24900},
    {"nama": "Apolo Snap Toys",           "harga": 29900},
    {"nama": "Apolo Majestic Sand",       "harga": 37900},
    {"nama": "Barbie Jet Tag",            "harga": 49900},
    {"nama": "Hot Wheels Basic",          "harga": 59900}
]

# =========================================================
# 2. PARAMETER GENETIC ALGORITHM (SESUAI SOAL)
# =========================================================
BUDGET = 125000
JUMLAH_KROMOSOM = 25    # Populasi
CROSSOVER_RATE = 0.23
MUTATION_RATE = 0.1
MAX_GENERASI = 55       # Iterasi Maksimal

# =========================================================
# 3. FUNGSI-FUNGSI LOGIKA GA
# =========================================================

def inisialisasi_populasi(jumlah):
    # Membuat populasi awal secara acak (0 atau 1)
    populasi = []
    for _ in range(jumlah):
        kromosom = [random.randint(0, 1) for _ in range(len(daftar_barang))]
        populasi.append(kromosom)
    return populasi

def hitung_fitness(kromosom):
    # Hitung total harga barang yang dipilih (bernilai 1)
    total_harga = 0
    for i in range(len(daftar_barang)):
        if kromosom[i] == 1:
            total_harga += daftar_barang[i]["harga"]
    
    # KENDALA: Tidak boleh melebihi budget
    if total_harga > BUDGET:
        # Penalti besar agar tidak dipilih
        return 999999999
    
    # TUJUAN: Meminimalkan sisa kembalian (Budget - Total)
    sisa_kembalian = BUDGET - total_harga
    return sisa_kembalian

def seleksi_roulette(populasi, nilai_fitness):
    # Semakin kecil fitness (sisa uang), semakin besar peluang terpilih
    # Kita balik nilainya karena ini masalah minimasi
    fitness_terbalik = []
    for f in nilai_fitness:
        if f == 0: 
            fitness_terbalik.append(1000) # Prioritas tinggi jika pas budget
        elif f > BUDGET: 
            fitness_terbalik.append(0)    # Abaikan jika over budget
        else:
            fitness_terbalik.append(1 / f)
            
    total = sum(fitness_terbalik)
    pick = random.uniform(0, total)
    current = 0
    for i in range(len(populasi)):
        current += fitness_terbalik[i]
        if current > pick:
            return populasi[i]
    return populasi[0]

def crossover(induk1, induk2):
    # Kawin silang satu titik
    if random.random() < CROSSOVER_RATE:
        titik = random.randint(1, len(daftar_barang) - 2)
        anak1 = induk1[:titik] + induk2[titik:]
        anak2 = induk2[:titik] + induk1[titik:]
        return anak1, anak2
    return induk1, induk2

def mutasi(kromosom):
    # Mutasi gen (Flip bit)
    for i in range(len(kromosom)):
        if random.random() < MUTATION_RATE:
            kromosom[i] = 1 - kromosom[i] # Ubah 0->1 atau 1->0
    return kromosom

# =========================================================
# 4. PROGRAM UTAMA (MAIN LOOP)
# =========================================================
if __name__ == "__main__":
    
    # Membangkitkan populasi awal
    populasi = inisialisasi_populasi(JUMLAH_KROMOSOM)
    
    # Header Tabel Output (Poin A Soal UAS)
    print(f"{'ITERASI':<10} | {'NILAI MINIMUM (SISA RUPIAH)':<30}")
    print("-" * 50)

    best_global_kromosom = []
    best_global_fitness = float('inf')

    # Loop Generasi
    for gen in range(MAX_GENERASI):
        
        nilai_fitness = [hitung_fitness(k) for k in populasi]
        
        # Cari terbaik di generasi ini
        min_fitness = min(nilai_fitness)
        idx_min = nilai_fitness.index(min_fitness)
        
        # Update Global Best
        if min_fitness < best_global_fitness:
            best_global_fitness = min_fitness
            best_global_kromosom = populasi[idx_min]
        
        # Cetak ke Tabel
        # Jika nilai penalty, tulis "Over Budget", jika tidak tulis angkanya
        if min_fitness > BUDGET:
            print(f"{gen + 1:<10} | {'Belum Optimal (Over)':<30}")
        else:
            print(f"{gen + 1:<10} | Rp {min_fitness:,}")
            
        # Regenerasi Populasi
        populasi_baru = []
        
        # Elitism (Simpan 1 terbaik agar tidak hilang)
        populasi_baru.append(populasi[idx_min])
        
        while len(populasi_baru) < JUMLAH_KROMOSOM:
            p1 = seleksi_roulette(populasi, nilai_fitness)
            p2 = seleksi_roulette(populasi, nilai_fitness)
            
            a1, a2 = crossover(p1, p2)
            
            a1 = mutasi(a1)
            a2 = mutasi(a2)
            
            populasi_baru.append(a1)
            if len(populasi_baru) < JUMLAH_KROMOSOM:
                populasi_baru.append(a2)
        
        populasi = populasi_baru

    # =========================================================
    # HASIL AKHIR 
    # =========================================================
    print("-" * 50)
    print("KESIMPULAN / HASIL AKHIR:")
    print("-" * 50)
    
    total_belanja = 0
    print("Barang yang direkomendasikan untuk dibeli:")
    
    nomor = 1
    for i in range(len(daftar_barang)):
        if best_global_kromosom[i] == 1:
            nama = daftar_barang[i]['nama']
            harga = daftar_barang[i]['harga']
            print(f"{nomor}. {nama:<25} (Rp {harga:,})")
            total_belanja += harga
            nomor += 1
            
    print("-" * 50)
    print(f"Total Pengeluaran : Rp {total_belanja:,}")
    print(f"Sisa Kembalian    : Rp {best_global_fitness:,}")
    print("=" * 50)