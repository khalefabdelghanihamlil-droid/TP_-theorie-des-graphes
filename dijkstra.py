def dijkstra(graphe, depart):
    distances = {sommet: float('inf') for sommet in graphe}
    precedents = {sommet: None for sommet in graphe}
    distances[depart] = 0
    non_visites = list(graphe.keys())

    while non_visites:
        courant = min(non_visites, key=lambda sommet: distances[sommet])

        if distances[courant] == float('inf'):
            break

        non_visites.remove(courant)

        for voisin, poids in graphe[courant].items():
            distance = distances[courant] + poids
            if distance < distances[voisin]:
                distances[voisin] = distance
                precedents[voisin] = courant

    return distances, precedents

def obtenir_chemin(precedents, arrivee):
    chemin = []
    courant = arrivee
    while courant is not None:
        chemin.insert(0, courant)
        courant = precedents[courant]
    return chemin

if __name__ == "__main__":
    graphe = {
        'A': {'B': 4, 'C': 2},
        'B': {'A': 4, 'C': 1, 'D': 5},
        'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
        'D': {'B': 5, 'C': 8, 'E': 2},
        'E': {'C': 10, 'D': 2}
    }

    depart = 'A'
    distances, precedents = dijkstra(graphe, depart)

    print("--- Théorie des Graphes - Dijkstra ---")
    print(f"Plus courts chemins depuis {depart} :")
    for sommet in graphe:
        chemin = obtenir_chemin(precedents, sommet)
        print(f"Vers {sommet} -> Distance : {distances[sommet]}, Chemin : {' -> '.join(chemin)}")
