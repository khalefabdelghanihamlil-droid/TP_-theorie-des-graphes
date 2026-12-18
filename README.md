# 🌐 Théorie des Graphes - TP L2/L3 Informatique

Ce dépôt regroupe mes travaux pratiques et implémentations des algorithmes fondamentaux de **Théorie des Graphes** en Python, développés dans le cadre de mon parcours en Informatique à l'Université de Boumerdès.

---

## 📂 Contenu du Projet

1. **`parcours_bfs_dfs.py`** : 
   - **Rôle :** Parcours en largeur (BFS) et en profondeur (DFS) d'un graphe représenté par un dictionnaire d'adjacence.
   - **Complexité :** $\mathcal{O}(V + E)$ (où $V$ est le nombre de sommets et $E$ le nombre d'arêtes).
   - **Exécution :** `python parcours_bfs_dfs.py`

2. **`dijkstra.py`** : 
   - **Rôle :** Calcul du plus court chemin à source unique dans un graphe pondéré à poids positifs.
   - **Complexité :** $\mathcal{O}(V^2)$ (version simple sans file de priorité complexe).
   - **Exécution :** `python dijkstra.py`

3. **`ford_fulkerson.py`** : 
   - **Rôle :** Calcul du flot maximum dans un réseau de transport (méthode Edmonds-Karp avec BFS).
   - **Complexité :** $\mathcal{O}(V \cdot E^2)$.
   - **Exécution :** `python ford_fulkerson.py`

4. **`kruskal.py`** : 
   - **Rôle :** Recherche de l'Arbre Couvrant de Poids Minimal (MST) d'un graphe connexe non orienté.
   - **Complexité :** $\mathcal{O}(E \log E)$.
   - **Exécution :** `python kruskal.py`

---

## 🚀 Utilisation
Chaque fichier est autonome et contient un exemple concret de TD exécutable directement :
```bash
python parcours_bfs_dfs.py
python dijkstra.py
python ford_fulkerson.py
python kruskal.py
```

---
**Auteur :** Abdelghani Hamlil — Université de Boumerdès (L3 Informatique)
