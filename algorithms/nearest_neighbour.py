import time

def rezolva_greedy(matrice_adiacenta, start_node="0"):
    noduri = list(matrice_adiacenta.keys())
    n = len(noduri)
    
    start_time = time.time()
    
    traseu = [start_node]
    vizitate = {start_node}
    cost_total = 0.0
    nod_curent = start_node
    
    while len(vizitate) < n:
        urmatorul_nod = None
        min_dist = float('inf')
        
        for nod in noduri:
            if nod not in vizitate:
                if matrice_adiacenta[nod_curent][nod] < min_dist:
                    min_dist = matrice_adiacenta[nod_curent][nod]
                    urmatorul_nod = nod
                    
        cost_total += min_dist
        traseu.append(urmatorul_nod)
        vizitate.add(urmatorul_nod)
        nod_curent = urmatorul_nod
        
    cost_total += matrice_adiacenta[nod_curent][start_node]
    traseu.append(start_node)
    
    timp_executie = round(time.time() - start_time, 4)
    return traseu, round(cost_total, 2), timp_executie, []