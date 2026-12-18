def bfs_chemin(capacites, source, puits, parent):
    visites = [False] * len(capacites)
    file = [source]
    visites[source] = True

    while file:
        u = file.pop(0)
        for ind, val in enumerate(capacites[u]):
            if not visites[ind] and val > 0:
                file.append(ind)
                visites[ind] = True
                parent[ind] = u
                if ind == puits:
                    return True
    return False

def ford_fulkerson(graphe_capacites, source, puits):
    n = len(graphe_capacites)
    capacites = [row[:] for row in graphe_capacites]
    parent = [-1] * n
    flot_max = 0

    while bfs_chemin(capacites, source, puits, parent):
        chemin_flot = float('inf')
        s = puits
        while s != source:
            p = parent[s]
            chemin_flot = min(chemin_flot, capacites[p][s])
            s = p

        flot_max += chemin_flot

        v = puits
        while v != source:
            p = parent[v]
            capacites[p][v] -= chemin_flot
            capacites[v][p] += chemin_flot
            v = p

    return flot_max

if __name__ == "__main__":
    # Matrice de capacités d'un réseau de transport
    # Sommets : 0: S, 1: A, 2: B, 3: T
    capacites = [
        [0, 16, 13, 0],
        [0, 0, 10, 12],
        [0, 4, 0, 14],
        [0, 0, 0, 0]
    ]

    source = 0
    puits = 3

    print("--- Théorie des Graphes - Ford-Fulkerson ---")
    print(f"Flot maximum de la source {source} vers le puits {puits} : {ford_fulkerson(capacites, source, puits)}")
