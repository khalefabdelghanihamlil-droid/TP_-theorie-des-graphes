def bfs(graphe, depart):
    visites = []
    file = [depart]

    while file:
        sommet = file.pop(0)
        if sommet not in visites:
            visites.append(sommet)
            for voisin in graphe.get(sommet, []):
                if voisin not in visites and voisin not in file:
                    file.append(voisin)

    return visites

def dfs(graphe, depart, visites=None):
    if visites is None:
        visites = []

    visites.append(depart)

    for voisin in graphe.get(depart, []):
        if voisin not in visites:
            dfs(graphe, voisin, visites)

    return visites

if __name__ == "__main__":
    graphe = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }

    print("--- Théorie des Graphes - TP BFS & DFS ---")
    print("Graphe :", graphe)
    print("BFS depuis A :", bfs(graphe, 'A'))
    print("DFS depuis A :", dfs(graphe, 'A'))
