import numpy as np
from python.direct_methods import gaussian_elimination

def solve_electrical_circuit():
    G = np.array([
        [ 2.5, -1.0, -0.5 ],
        [-1.0,  3.0, -1.0 ],
        [-0.5, -1.0,  2.5 ]
    ])

    I = np.array([5.0, 0.0, 2.0])
    potentials = gaussian_elimination(G, I)

    for i, v in enumerate(potentials, start=1):
        print(f"Nœud {i} : {v:.4f} V")

if __name__ == "__main__":
    solve_electrical_circuit()
