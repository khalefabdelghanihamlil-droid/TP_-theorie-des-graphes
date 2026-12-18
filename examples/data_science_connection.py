import numpy as np
from python.direct_methods import solve_cholesky

def linear_regression_cholesky():
    np.random.seed(42)
    m, p = 200, 3

    X_raw = np.random.randn(m, p)
    X = np.hstack([np.ones((m, 1)), X_raw])

    true_beta = np.array([2.5, 1.2, -3.0, 0.8])
    y = np.dot(X, true_beta) + 0.5 * np.random.randn(m)

    A = np.dot(X.T, X)
    b = np.dot(X.T, y)

    estimated_beta = solve_cholesky(A, b)
    mse = np.mean((np.dot(X, estimated_beta) - y) ** 2)
    print(f"MSE : {mse:.6f}")

if __name__ == "__main__":
    linear_regression_cholesky()
