def trouver(parent, i):
    if parent[i] == i:
        return i
    return trouver(parent, parent[i])

def union(parent, rang, x, y):
    racine_x = trouver(parent, x)
    racine_y = trouver(parent, y)

    if rang[racine_x] < rang[racine_y]:
        parent[racine_x] = racine_y
    elif rang[racine_x] > rang[racine_y]:
        parent[racine_y] = racine_x
    else:
        parent[racine_y] = racine_x
        rang[racine_x] += 1

def kruskal(sommets, aretes):
    aretes.sort(key=lambda item: item[2])
    parent = {}
    rang = {}

    for sommet in sommets:
        parent[sommet] = sommet
        rang[sommet] = 0

    mst = []
    for u, v, poids in aretes:
        racine_u = trouver(parent, u)
        racine_v = trouver(parent, v)

        if racine_u != racine_v:
            mst.append((u, v, poids))
            union(parent, rang, racine_u, racine_v)

    return mst

if __name__ == "__main__":
    sommets = ['A', 'B', 'C', 'D', 'E']
    aretes = [
        ('A', 'B', 4),
        ('A', 'C', 2),
        ('B', 'C', 1),
        ('B', 'D', 5),
        ('C', 'D', 8),
        ('C', 'E', 10),
        ('D', 'E', 2)
    ]

    mst = kruskal(sommets, aretes)

    print("--- Théorie des Graphes - Kruskal (MST) ---")
    print("Arêtes de l'arbre couvrant minimal :")
    poids_total = 0
    for u, v, poids in mst:
        print(f"  {u} - {v} : {poids}")
        poids_total += poids
    print(f"Poids total de l'MST : {poids_total}")
