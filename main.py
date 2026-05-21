import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import random
import numpy as np

class GeneticAlgorithmKnapsack:
    def __init__(self, nim, max_weight, profits, weights, pop_size=10, generations=50, mut_rate=0.1):
        self.nim = str(nim)
        self.max_weight = max_weight
        self.profits = profits
        self.weights = weights
        self.num_items = len(profits)
        self.pop_size = pop_size
        self.generations = generations
        self.mut_rate = mut_rate
        
        self.determine_methods()

    def determine_methods(self):
        # Mengambil 2 digit terakhir NIM
        if len(self.nim) < 2:
            raise ValueError("NIM harus minimal 2 digit")
        d1 = int(self.nim[-2])
        d2 = int(self.nim[-1])
        sum_d = (d1 + d2) % 10

        # Penentuan Seleksi
        self.sel_method = "RWS" if d1 in [0, 2, 4, 6, 8] else "TS"
        
        # Penentuan Crossover
        if d2 in [0, 3, 6, 9]: self.cross_method = "One Point"
        elif d2 in [1, 4, 7]: self.cross_method = "Two Point"
        else: self.cross_method = "Uniform"

        # Penentuan Mutasi
        if sum_d in [0, 3, 6, 9]: self.mut_method = "Swap"
        elif sum_d in [1, 4, 7]: self.mut_method = "Inversion"
        else: self.mut_method = "Uniform"

    def fitness(self, chromosome):
        total_weight = sum(chromosome[i] * self.weights[i] for i in range(self.num_items))
        total_profit = sum(chromosome[i] * self.profits[i] for i in range(self.num_items))
        if total_weight > self.max_weight:
            return 0 # Penalti jika melebihi kapasitas gudang
        return total_profit

    def selection(self, population, fitnesses):
        if self.sel_method == "RWS":
            total_fit = sum(fitnesses)
            if total_fit == 0: return random.choice(population)
            pick = random.uniform(0, total_fit)
            current = 0
            for i, ind in enumerate(population):
                current += fitnesses[i]
                if current > pick:
                    return ind
            return population[-1]
        elif self.sel_method == "TS":
            k = max(2, len(population) // 3)
            tournament = random.sample(list(zip(population, fitnesses)), k)
            return max(tournament, key=lambda x: x[1])[0]

    def crossover(self, p1, p2):
        if self.cross_method == "One Point":
            pt = random.randint(1, self.num_items - 1)
            return p1[:pt] + p2[pt:], p2[:pt] + p1[pt:]
        elif self.cross_method == "Two Point":
            pt1, pt2 = sorted(random.sample(range(1, self.num_items), 2))
            c1 = p1[:pt1] + p2[pt1:pt2] + p1[pt2:]
            c2 = p2[:pt1] + p1[pt1:pt2] + p2[pt2:]
            return c1, c2
        elif self.cross_method == "Uniform":
            c1, c2 = [], []
            for i in range(self.num_items):
                if random.random() > 0.5:
                    c1.append(p1[i]); c2.append(p2[i])
                else:
                    c1.append(p2[i]); c2.append(p1[i])
            return c1, c2

    def mutation(self, chromosome):
        chrom = list(chromosome)
        if random.random() < self.mut_rate:
            if self.mut_method == "Swap":
                idx1, idx2 = random.sample(range(self.num_items), 2)
                chrom[idx1], chrom[idx2] = chrom[idx2], chrom[idx1]
            elif self.mut_method == "Inversion":
                idx1, idx2 = sorted(random.sample(range(self.num_items), 2))
                chrom[idx1:idx2+1] = reversed(chrom[idx1:idx2+1])
            elif self.mut_method == "Uniform":
                for i in range(self.num_items):
                    if random.random() < 0.5:
                        chrom[i] = 1 - chrom[i]
        return chrom

    def run(self):
        population = [[random.randint(0, 1) for _ in range(self.num_items)] for _ in range(self.pop_size)]
        history_best = []

        for gen in range(self.generations):
            fitnesses = [self.fitness(ind) for ind in population]
            best_fit = max(fitnesses)
            history_best.append(best_fit)

            new_pop = []
            while len(new_pop) < self.pop_size:
                p1 = self.selection(population, fitnesses)
                p2 = self.selection(population, fitnesses)
                c1, c2 = self.crossover(p1, p2)
                new_pop.extend([self.mutation(c1), self.mutation(c2)])
            
            population = new_pop[:self.pop_size]

        # Ambil hasil terbaik akhir
        fitnesses = [self.fitness(ind) for ind in population]
        best_idx = np.argmax(fitnesses)
        return population[best_idx], fitnesses[best_idx], history_best

# --- GUI MENGGUNAKAN TKINTER ---
def run_gui():
    def execute_ga():
        try:
            nim = entry_nim.get()
            max_weight = int(entry_cap.get())
            # Parse profits & weights
            profits = [int(x.strip()) for x in entry_profits.get().split(',')]
            weights = [int(x.strip()) for x in entry_weights.get().split(',')]
            
            if len(profits) != len(weights):
                messagebox.showerror("Error", "Jumlah Keuntungan dan Ukuran harus sama!")
                return

            ga = GeneticAlgorithmKnapsack(nim, max_weight, profits, weights)
            best_chrom, best_fit, history = ga.run()
            
            # Hitung total berat barang yang diambil
            total_weight_taken = sum(best_chrom[i] * weights[i] for i in range(len(best_chrom)))
            
            # Menampilkan hasil
            result_text = f"--- HASIL ALGORITMA ---\n"
            result_text += f"NIM: {nim}\n"
            result_text += f"Metode Seleksi: {ga.sel_method}\n"
            result_text += f"Metode Crossover: {ga.cross_method}\n"
            result_text += f"Metode Mutasi: {ga.mut_method}\n\n"
            result_text += f"Kromosom Terbaik: {best_chrom}\n"
            result_text += f"Barang Terpilih (Index): {[i+1 for i, val in enumerate(best_chrom) if val == 1]}\n"
            result_text += f"Total Keuntungan: {best_fit}\n"
            result_text += f"Total Ukuran Digunakan: {total_weight_taken} / {max_weight}\n"
            
            text_result.delete(1.0, tk.END)
            text_result.insert(tk.END, result_text)

            # Menampilkan plot matplotlib
            plt.figure("Grafik Algoritma Genetika")
            plt.plot(history, marker='o', color='b')
            plt.title('Perkembangan Keuntungan Terbaik Tiap Generasi')
            plt.xlabel('Generasi')
            plt.ylabel('Keuntungan Maksimal')
            plt.grid(True)
            plt.show()

        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan input:\n{str(e)}")

    root = tk.Tk()
    root.title("Penyelesaian Praktikum 10 - Algoritma Genetika")
    root.geometry("450x600")

    tk.Label(root, text="Masukkan NIM Anda:").pack(pady=5)
    entry_nim = tk.Entry(root)
    entry_nim.pack()

    tk.Label(root, text="Ukuran Maksimal Gudang:").pack(pady=5)
    entry_cap = tk.Entry(root)
    entry_cap.pack()

    tk.Label(root, text="Keuntungan Barang (Pisahkan dengan koma):").pack(pady=5)
    tk.Label(root, text="Contoh: 10, 20, 15, 30, 25", fg="grey").pack()
    entry_profits = tk.Entry(root, width=40)
    entry_profits.pack()

    tk.Label(root, text="Ukuran Barang (Pisahkan dengan koma):").pack(pady=5)
    tk.Label(root, text="Contoh: 5, 10, 3, 8, 12", fg="grey").pack()
    entry_weights = tk.Entry(root, width=40)
    entry_weights.pack()

    tk.Button(root, text="JALANKAN ALGORITMA", command=execute_ga, bg="green", fg="white").pack(pady=20)

    text_result = tk.Text(root, height=12, width=50)
    text_result.pack()

    root.mainloop()

if __name__ == "__main__":
    run_gui()