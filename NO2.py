import random

# =========================================================
# NAMA : Muhammad Yusuf
# NIM  : 2300018316
# =========================================================

# =========================================================
# 1. DATA JARAK (DARI KOS KE MAKAM WALI SONGO)
# =========================================================
destinations = [
    ["Makam Sunan Gunung Jati", 312],
    ["Makam Sunan Kalijaga", 143],
    ["Makam Sunan Kudus", 154],
    ["Makam Sunan Muria", 173],
    ["Makam Sunan Bonang", 219],
    ["Makam Sunan Drajat", 298],
    ["Makam Sunan Gresik", 315],
    ["Makam Sunan Giri", 312],
    ["Makam Sunan Ampel", 330]
]

# =========================================================
# 2. PARAMETER ACO
# =========================================================
parameters = {
    'Q': 100,            # Intensitas pheromone
    'rho': 0.05,         # Evaporation
    'antSize': 17,       # Banyak semut
    'destinations': destinations,
    'maxIter': 35        # Iterasi maksimum
}

# =========================================================
# KELAS ANT COLONY OPTIMIZATION
# =========================================================
class AntColonyOptimizationTSP:
    def __init__(self, parameters):
        self.params = parameters
        self.destinations = parameters['destinations']
        
        # Inisialisasi Pheromone (Awalnya semua 1.0)
        self.pheromones = [1.0] * len(self.destinations)
        
        # Hitung Visibilitas (Heuristik = 1/Jarak)
        self.visibility = []
        for item in self.destinations:
            jarak = item[1]
            self.visibility.append(1.0 / jarak)

    def ACOTSProblem(self):
        # Ambil parameter
        Q = self.params['Q']
        rho = self.params['rho']
        antSize = self.params['antSize']
        maxIter = self.params['maxIter']

        # Header Tabel Output (Poin A)
        print(f"{'ITERASI':<10} | {'NILAI MINIMUM (JARAK KM)':<30}")
        print("-" * 45)

        global_best_dist = float('inf')
        global_best_name = ""

        # --- MULAI LOOP ITERASI ---
        for iter in range(maxIter):
            
            iter_distances = [] 
            iter_names = []

            # --- SETIAP SEMUT MEMILIH TUJUAN ---
            for i in range(antSize):
                probs = []
                for idx in range(len(self.destinations)):
                    tau = self.pheromones[idx]
                    eta = self.visibility[idx]
                    prob = (tau ** 1) * (eta ** 1)
                    probs.append(prob)
                
                total_prob = sum(probs)
                r = random.uniform(0, total_prob)
                current_sum = 0
                selected_idx = 0
                
                for idx, p in enumerate(probs):
                    current_sum += p
                    if r <= current_sum:
                        selected_idx = idx
                        break
                
                chosen_dist = self.destinations[selected_idx][1]
                chosen_name = self.destinations[selected_idx][0]
                
                iter_distances.append(chosen_dist)
                iter_names.append(chosen_name)

            # --- EVALUASI ITERASI INI ---
            min_dist_iter = min(iter_distances)
            
            if min_dist_iter < global_best_dist:
                global_best_dist = min_dist_iter
                best_idx_global = iter_distances.index(min_dist_iter)
                global_best_name = iter_names[best_idx_global]

            # --- UPDATE PHEROMONE ---
            for k in range(len(self.pheromones)):
                self.pheromones[k] = self.pheromones[k] * (1 - rho)
            
            for dist in iter_distances:
                for k in range(len(self.destinations)):
                    if self.destinations[k][1] == dist:
                        self.pheromones[k] += (Q / dist)
                        break 

            # Output Baris Tabel
            print(f"{iter + 1:<10} | {min_dist_iter}")

        # --- HASIL AKHIR (Poin B) ---
        print("-" * 45)
        print("KESIMPULAN / HASIL AKHIR:")
        print(f"Rute Terpendek Global : {global_best_name}")
        print(f"Jarak Tempuh Minimum  : {global_best_dist} km")
        print("=" * 45)

# =========================================================
# JALANKAN PROGRAM UTAMA
# =========================================================
if __name__ == "__main__":
    aco = AntColonyOptimizationTSP(parameters)
    aco.ACOTSProblem()