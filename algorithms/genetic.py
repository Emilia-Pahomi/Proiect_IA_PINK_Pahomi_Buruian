import random
import time

def calculeaza_cost_traseu(traseu, matrice):
    cost = 0.0
    for i in range(len(traseu) - 1):
        cost += matrice[traseu[i]][traseu[i+1]]
    return cost

def rezolva_ga(matrice_adiacenta, pop_size=100, generatii=200, rata_mutatie=0.05, start_node="0"):
    noduri_rest = [n for n in matrice_adiacenta.keys() if n != start_node]
    
    # 1. Inițializare populație
    populatie = []
    for _ in range(pop_size):
        individ = random.sample(noduri_rest, len(noduri_rest))
        populatie.append(individ)
        
    istoric_convergenta = []
    start_time = time.time()
    
    for gen in range(generatii):
        # Evaluare fitness (cost minim)
        populatie = sorted(populatie, key=lambda ind: calculeaza_cost_traseu([start_node] + ind + [start_node], matrice_adiacenta))
        
        cel_mai_bun_curent = [start_node] + populatie[0] + [start_node]
        cost_curent = calculeaza_cost_traseu(cel_mai_bun_curent, matrice_adiacenta)
        istoric_convergenta.append(cost_curent)
        
        # Generare generație nouă
        noua_pop = populatie[:int(pop_size * 0.2)] # Elitism 20%
        
        while len(noua_pop) < pop_size:
            # Selecție (Turneu)
            p1 = min(random.sample(populatie, 5), key=lambda ind: calculeaza_cost_traseu([start_node] + ind + [start_node], matrice_adiacenta))
            p2 = min(random.sample(populatie, 5), key=lambda ind: calculeaza_cost_traseu([start_node] + ind + [start_node], matrice_adiacenta))
            
            # Crossover (Ordered Crossover - OX pentru permutări valide)
            tai_1, tai_2 = sorted(random.sample(range(len(p1)), 2))
            copil = [None] * len(p1)
            copil[tai_1:tai_2] = p1[tai_1:tai_2]
            
            poz = tai_2
            for gena in p2:
                if gena not in copil:
                    if poz >= len(p1):
                        poz = 0
                    while copil[poz] is not None:
                        poz = (poz + 1) % len(p1)
                    copil[poz] = gena
            
            # Mutație (Swap Mutation)
            if random.random() < rata_mutatie:
                idx1, idx2 = random.sample(range(len(copil)), 2)
                copil[idx1], copil[idx2] = copil[idx2], copil[idx1]
                
            noua_pop.append(copil)
            
        populatie = noua_pop

    populatie = sorted(populatie, key=lambda ind: calculeaza_cost_traseu([start_node] + ind + [start_node], matrice_adiacenta))
    cel_mai_bun_traseu = [start_node] + populatie[0] + [start_node]
    cost_final = round(calculeaza_cost_traseu(cel_mai_bun_traseu, matrice_adiacenta), 2)
    
    return cel_mai_bun_traseu, cost_final, round(time.time() - start_time, 4), istoric_convergenta