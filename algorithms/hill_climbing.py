import random
import time

def calculeaza_cost(traseu, matrice):
    return sum(matrice[traseu[i]][traseu[i+1]] for i in range(len(traseu) - 1))

def rezolva_hill_climbing(matrice_adiacenta, max_iterații=1000, start_node="0"):
    noduri_rest = [n for n in matrice_adiacenta.keys() if n != start_node]
    traseu_curent = [start_node] + random.sample(noduri_rest, len(noduri_rest)) + [start_node]
    cost_curent = calculeaza_cost(traseu_curent, matrice_adiacenta)
    
    start_time = time.time()
    istoric = []
    
    for _ in range(max_iterații):
        istoric.append(cost_curent)
        idx1, idx2 = random.sample(range(1, len(traseu_curent) - 1), 2)
        
        nou_traseu = list(traseu_curent)
        nou_traseu[idx1], nou_traseu[idx2] = nou_traseu[idx2], nou_traseu[idx1]
        nou_cost = calculeaza_cost(nou_traseu, matrice_adiacenta)
        
        if nou_cost < cost_curent:
            cost_curent = nou_cost
            traseu_curent = nou_traseu
            
    return traseu_curent, round(cost_curent, 2), round(time.time() - start_time, 4), istoric