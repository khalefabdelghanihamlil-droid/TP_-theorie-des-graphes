import time
import numpy as np
import matplotlib.pyplot as plt
from python.direct_methods import gaussian_elimination, solve_lu, solve_cholesky
from python.iterative_methods import jacobi, gauss_seidel
from python.utils import residual_norm

def generate_diagonally_dominant_spd_matrix(n):
    np.random.seed(42)
    A = np.random.randn(n, n)
    A = np.dot(A, A.T)
    for i in range(n):
        A[i, i] = sum(abs(A[i, j]) for j in range(n) if j != i) + 5.0
    b = np.random.randn(n)
    return A, b

def run_benchmarks():
    sizes = [10, 30, 50, 80, 100]
    methods = {
        "Gauss": lambda A, b: gaussian_elimination(A, b),
        "LU": lambda A, b: solve_lu(A, b),
        "Cholesky": lambda A, b: solve_cholesky(A, b),
        "Jacobi": lambda A, b: jacobi(A, b, max_iter=3000, tol=1e-5)[0],
        "Gauss-Seidel": lambda A, b: gauss_seidel(A, b, max_iter=3000, tol=1e-5)[0]
    }

    results_time = {m: [] for m in methods}
    results_res = {m: [] for m in methods}

    for n in sizes:
        A, b = generate_diagonally_dominant_spd_matrix(n)
        for name, solver in methods.items():
            start_time = time.time()
            try:
                x = solver(A, b)
                elapsed = time.time() - start_time
                res = residual_norm(A, x, b)
            except Exception:
                elapsed = np.nan
                res = np.nan

            results_time[name].append(elapsed)
            results_res[name].append(res)

    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)
    for name, times in results_time.items():
        plt.plot(sizes, times, marker='o', label=name)
    plt.xlabel("n")
    plt.ylabel("Temps (s)")
    plt.title("Temps d'exécution")
    plt.legend()
    plt.grid(True)

    plt.subplot(1, 2, 2)
    for name, ress in results_res.items():
        plt.semilogy(sizes, ress, marker='s', label=name)
    plt.xlabel("n")
    plt.ylabel("Résidu")
    plt.title("Précision")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.savefig("benchmark_results.png", dpi=300)

if __name__ == "__main__":
    run_benchmarks()
