# 🧮 Numerical Linear Algebra Lab

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![C++](https://img.shields.io/badge/C++-17-orange.svg)](https://en.cppreference.com/w/cpp/17)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Laboratoire d'Algèbre Linéaire Numérique et de Calcul Scientifique, développé *from scratch* en **Python** et **C++ (C++17)**. 

Ce projet s'inscrit dans le cadre de mon parcours en L3 Informatique (Université de Boumerdès) et de ma candidature en Master Data Science en France. Il illustre la maîtrise rigoureuse des méthodes directes et itératives de résolution de systèmes linéaires, ainsi que leur application directe en optimisation et en Data Science (Régression Linéaire OLS).

---

## 📂 Structure du Projet

```text
numerical-linear-algebra-lab/
│
├── python/               # Implémentations Python from scratch
│   ├── __init__.py
│   ├── direct_methods.py   # Gauss, Gauss-Jordan, LU, Cholesky
│   ├── iterative_methods.py# Jacobi, Gauss-Seidel
│   └── utils.py            # Validation et norme du résidu
│
├── cpp/                  # Implémentations C++ moderne (C++17)
│   ├── CMakeLists.txt
│   ├── include/
│   │   └── linalg.hpp
│   └── src/
│       ├── linalg.cpp
│       └── main.cpp
│
├── tests/                # Tests unitaires automatisés
│   └── test_python_linalg.py
│
├── benchmarks/           # Analyse de performance et scalabilité
│   └── benchmark.py
│
├── examples/             # Cas d'application réels
│   ├── electrical_circuit.py       # Analyse nodale (circuits électriques)
│   └── data_science_connection.py  # Régression linéaire multiple (OLS)
│
└── README.md
```

---

## 📐 Rappels Mathématiques & Algorithmiques

Soit le système linéaire d'équations :
$$A x = b$$
où $A \in \mathbb{M}_n(\mathbb{R})$, $x \in \mathbb{R}^n$ est le vecteur inconnu et $b \in \mathbb{R}^n$ est le second membre.

### 1. Méthodes Directes
Les méthodes directes fournissent la solution exacte en un nombre fini d'opérations arithmétiques (en l'absence d'erreurs d'arrondi).

*   **Élimination de Gauss (avec pivotement partiel) :** Transforme $A$ en matrice triangulaire supérieure $U$ par combinaisons linéaires de lignes. Le pivotement partiel garantit la stabilité numérique en évitant les divisions par des valeurs proches de zéro.
    *   *Complexité :* $\mathcal{O}(n^3)$ opérations.
*   **Gauss-Jordan :** Variante de l'élimination de Gauss qui réduit directement la matrice augmentée $[A \mid b]$ sous forme diagonale $[I \mid x]$, fournissant directement $x$.
    *   *Complexité :* $\mathcal{O}(n^3)$ opérations (légèrement plus coûteux en nombre d'opérations que Gauss simple).
*   **Décomposition LU (Doolittle) :** Factorise $A$ sous la forme $A = L U$, où $L$ est triangulaire inférieure (avec des 1 sur la diagonale) et $U$ est triangulaire supérieure. Résolution par descente ($Ly = b$) puis remontée ($Ux = y$).
    *   *Complexité :* $\mathcal{O}(n^3)$ pour la factorisation, puis $\mathcal{O}(n^2)$ par second membre.
*   **Décomposition de Cholesky :** Factorise une matrice symétrique définie positive $A$ sous la forme $A = L L^T$, où $L$ est triangulaire inférieure. Deux fois plus rapide que LU.
    *   *Complexité :* $\frac{1}{3}n^3$ opérations $\mathcal{O}(n^3)$.

### 2. Méthodes Itératives
Les méthodes itératives construisent une suite de vecteurs $(x^{(k)})_{k \in \mathbb{N}}$ convergeant vers la solution exacte $x$. Elles sont particulièrement adaptées aux matrices creuses de grande taille.

*   **Méthode de Jacobi :** 
    $$x_i^{(k+1)} = \frac{1}{A_{ii}} \left( b_i - \sum_{j \neq i} A_{ij} x_j^{(k)} \right)$$
    *   *Condition de convergence :* $A$ doit être à diagonale strictement dominante.
*   **Méthode de Gauss-Seidel :** Utilise les composantes les plus récemment calculées dès qu'elles sont disponibles au sein de la même itération :
    $$x_i^{(k+1)} = \frac{1}{A_{ii}} \left( b_i - \sum_{j < i} A_{ij} x_j^{(k+1)} - \sum_{j > i} A_{ij} x_j^{(k)} \right)$$

---

## 📊 Tableau Comparatif des Méthodes

| Méthode | Type | Conditions Requises | Complexité Temporelle | Avantages | Limites |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Gauss (Pivot partiel)** | Directe | $\det(A) \neq 0$ | $\mathcal{O}(n^3)$ | Robuste, universelle | Coûteux pour $n$ très grand |
| **Gauss-Jordan** | Directe | $\det(A) \neq 0$ | $\mathcal{O}(n^3)$ | Simple conceptuellement | Plus de calculs que Gauss |
| **Décomposition LU** | Directe | $\det(A_k) \neq 0, \forall k$ | $\mathcal{O}(n^3)$ (puis $\mathcal{O}(n^2)$) | Efficace si plusieurs $b$ | Stabilité requiert pivotement |
| **Cholesky** | Directe | Symétrique définie positive | $\frac{1}{3}\mathcal{O}(n^3)$ | 2x plus rapide que LU | Restrictif (Symétrique + Def. Pos.) |
| **Jacobi** | Itérative | Diagonale dominante | $\mathcal{O}(n^2)$ par itération | Parallélisable facilement | Convergence lente / parfois divergente |
| **Gauss-Seidel** | Itérative | Diagonale dominante | $\mathcal{O}(n^2)$ par itération | Converge 2x plus vite que Jacobi | Non parallélisable naïvement |

---

## 🚀 Guide d'Utilisation

### 1. Exécution des Tests Python
```bash
python -m pytest tests/test_python_linalg.py
```

### 2. Exécution des Benchmarks (génération du graphique)
```bash
python benchmarks/benchmark.py
```

### 3. Exemples d'Application
*   **Analyse de circuit électrique :**
    ```bash
    python examples/electrical_circuit.py
    ```
*   **Connexion Data Science (Régression Linéaire OLS via Cholesky) :**
    ```bash
    python examples/data_science_connection.py
    ```

### 4. Compilation et Exécution C++ (C++17)
```bash
cd cpp
mkdir build && cd build
cmake ..
cmake --build .
./linalg_demo
```

---

## 📈 Résultats de Benchmark (Résumé)

Sur des matrices symétriques définies positives de dimensions $n \in [10, 100]$ :
*   Les méthodes directes (**Cholesky**, **LU**) affichent des temps d'exécution quasi-instantanés ($\le 0.002$ s pour $n=100$) avec une précision machine maximale ($\|Ax - b\| \le 10^{-14}$).
*   **Cholesky** surpasse systématiquement LU et Gauss en termes de rapidité sur les matrices creuses / symétriques.
*   Les méthodes itératives (**Jacobi**, **Gauss-Seidel**) montrent d'excellentes performances en nombre d'itérations lorsque la matrice est à forte dominance diagonale, mais voient leur temps augmenter si le conditionnement se dégrade.

---

## 📜 Auteur & Contexte Académique
*   **Auteur :** Abdelghani Khalef
*   **Formation :** L3 Informatique (Systèmes d'Information) — Université de Boumerdès
*   **Projet d'admission Master Data Science (France)**
