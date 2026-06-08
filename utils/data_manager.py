import json
import math
import random
import os

def genereaza_harta(numar_noduri, latime_canvas=750, inaltime_canvas=420):
    """Generează puncte aleatorii (X, Y) reprezentând locațiile dronelor"""
    noduri = {}
    for i in range(numar_noduri):
        x = random.randint(40, latime_canvas - 40)
        y = random.randint(40, inaltime_canvas - 40)
        noduri[str(i)] = {"x": x, "y": y}
    return noduri

def calculeaza_matrice_adiacenta(noduri):
    """Calculează distanțele Euclidiene între toate perechile de noduri"""
    matrice = {}
    for id_a, coord_a in noduri.items():
        matrice[id_a] = {}
        for id_b, coord_b in noduri.items():
            if id_a == id_b:
                matrice[id_a][id_b] = 0.0
            else:
                dist = math.sqrt((coord_a["x"] - coord_b["x"])**2 + (coord_a["y"] - coord_b["y"])**2)
                matrice[id_a][id_b] = round(dist, 2)
    return matrice

def salveaza_set_date(nume_fisier, noduri, matrice):
    """Salvează datele hărții în folderul data/ în format JSON"""
    date_proiect = {
        "noduri": noduri,
        "matrice_adiacenta": matrice
    }
    os.makedirs("data", exist_ok=True)
    cale_completa = os.path.join("data", nume_fisier)
    with open(cale_completa, "w", encoding="utf-8") as f:
        json.dump(date_proiect, f, indent=4)
    return cale_completa

def listeaza_fisiere_salvate():
    """Returnează o listă cu toate fișierele de configurare salvate anterior"""
    if not os.path.exists("data"):
        return []
    return [f for f in os.listdir("data") if f.endswith(".json")]

def incarca_set_date(nume_fisier):
    """Încarcă harta și matricea dintr-un fișier JSON existent"""
    cale_completa = os.path.join("data", nume_fisier)
    if not os.path.exists(cale_completa):
        return None, None
    with open(cale_completa, "r", encoding="utf-8") as f:
        date = json.load(f)
    return date["noduri"], date["matrice_adiacenta"]