import random
import math
import time

def calculeaza_cost(traseu, matrice):
    return sum(matrice[traseu[i]][traseu[i+1]] for i in range(len(traseu) - 1))

def rezolva_sa(matrice_adiacenta, temp_init=1000.0, alpha=0.95, start_node="0"):
    noduri_rest = [n for n in matrice_adiacenta.keys() if n != start_node]
    traseu_curent = [start_node] + random.sample(noduri_rest, len(noduri_rest)) + [start_node]
    cost_curent = calculeaza_cost(traseu_curent, matrice_adiacenta)
    
    cel_mai_bun_traseu = list(traseu_curent)
    cel_mai_bun_cost = cost_curent
    
    T = temp_init
    istoric_convergenta = []
    start_time = time.time()
    
    while T > 0.1:
        istoric_convergenta.append(cel_mai_bun_cost)
        
        # Generare vecin prin inversarea a două noduri (Swap)
        idx1, idx2 = sorted(random.sample(range(1, len(traseu_curent) - 1), 2))
        nou_traseu = list(traseu_curent)
        nou_traseu[idx1:idx2] = reversed(nou_traseu[idx1:idx2])
        
        nou_cost = calculeaza_cost(nou_traseu, matrice_adiacenta)
        delta = nou_cost - cost_curent
        
        if delta < 0 or random.random() < math.exp(-delta / T):
            traseu_curent = nou_traseu
            cost_curent = nou_cost
            if cost_curent < cel_mai_bun_cost:
                cel_mai_bun_cost = cost_curent
                cel_mai_bun_traseu = list(traseu_curent)
                
        T *= alpha
        
    return cel_mai_bun_traseu, round(cel_mai_bun_cost, 2), round(time.time() - start_time, 4), istoric_convergenta