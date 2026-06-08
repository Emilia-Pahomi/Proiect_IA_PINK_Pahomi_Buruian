import time

def rezolva_bkt(matrice_adiacenta, start_node="0"):
    noduri = list(matrice_adiacenta.keys())
    n = len(noduri)
    cel_mai_bun_cost = float('inf')
    cel_mai_bun_traseu = []
    
    start_time = time.time()
    
    def backtrack(nod_curent, vizitate, traseu_curent, cost_curent):
        nonlocal cel_mai_bun_cost, cel_mai_bun_traseu
        
        if len(vizitate) == n:
            # Adăugăm întoarcerea la nodul de start
            cost_total = cost_curent + matrice_adiacenta[nod_curent][start_node]
            if cost_total < cel_mai_bun_cost:
                cel_mai_bun_cost = round(cost_total, 2)
                cel_mai_bun_traseu = traseu_curent + [start_node]
            return

        for urmatorul in noduri:
            if urmatorul not in vizitate:
                nou_cost = cost_curent + matrice_adiacenta[nod_curent][urmatorul]
                # Pruning elemental (optimizare prin tăierea ramurilor ineficiente)
                if nou_cost < cel_mai_bun_cost:
                    vizitate.add(urmatorul)
                    backtrack(urmatorul, vizitate, traseu_curent + [urmatorul], nou_cost)
                    vizitate.remove(urmatorul)

    vizitate_init = {start_node}
    backtrack(start_node, vizitate_init, [start_node], 0.0)
    
    timp_executie = round(time.time() - start_time, 4)
    return cel_mai_bun_traseu, cel_mai_bun_cost, timp_executie, []