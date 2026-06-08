import os
import re

class NLPEngine:
    def __init__(self):
        self.stop_words = set()
        self.pozitive = set()
        self.negative = set()
        self.incarca_dictionare()

    def incarca_dictionare(self):
        """Încarcă sau creează implicit fișierele de dicționar cerute de barem"""
        cale_dict = os.path.join("assets", "dictionaries")
        os.makedirs(cale_dict, exist_ok=True)
        
        # Fișiere implicite
        f_stop = os.path.join(cale_dict, "stopwords.txt")
        f_poz = os.path.join(cale_dict, "pozitive.txt")
        f_neg = os.path.join(cale_dict, "negative.txt")
        
        # FIX: Am adăugat encoding="utf-8" la scriere pentru a preveni UnicodeEncodeError
        if not os.path.exists(f_stop):
            with open(f_stop, "w", encoding="utf-8") as f: 
                f.write("si\nla\no\nun\ncu\nde\npe\nca\npentru\neste\nsunt")
                
        if not os.path.exists(f_poz):
            with open(f_poz, "w", encoding="utf-8") as f: 
                f.write("bun\neficient\nrapid\nexcelent\nperformant\nsmart\nfrumos")
                
        if not os.path.exists(f_neg):
            with open(f_neg, "w", encoding="utf-8") as f: 
                f.write("rau\ngreu\nlent\nincomod\neroare\nproblematic") # Am curățat și caracterele asiatice care s-au strecurat din greșeală

        # Citire date (rămâne neschimbat, era deja corect)
        with open(f_stop, "r", encoding="utf-8") as f: self.stop_words = set(f.read().splitlines())
        with open(f_poz, "r", encoding="utf-8") as f: self.pozitive = set(f.read().splitlines())
        with open(f_neg, "r", encoding="utf-8") as f: self.negative = set(f.read().splitlines())

    def analizeaza_text(self, text):
        """Procesează textul și returnează statisticile obținute prin dicționare"""
        cuvinte = re.findall(r'\b\w+\b', text.lower())
        
        total_cuvinte = len(cuvinte)
        cuvinte_filtrate = [w for w in cuvinte if w not in self.stop_words]
        
        frecvente = {}
        scor_sentiment = 0
        nr_poz = 0
        nr_neg = 0
        
        for w in cuvinte_filtrate:
            frecvente[w] = frecvente.get(w, 0) + 1
            if w in self.pozitive:
                scor_sentiment += 1
                nr_poz += 1
            elif w in self.negative:
                scor_sentiment -= 1
                nr_neg += 1
                
        # Sortare cuvinte cheie
        top_cuvinte = sorted(frecvente.items(), key=lambda x: x[1], reverse=True)[:5]
        
        # Etichetă sentiment
        if scor_sentiment > 0: starea = "POZITIV"
        elif scor_sentiment < 0: starea = "NEGATIV"
        else: starea = "NEUTRU"
        
        return {
            "total": total_cuvinte,
            "curatate": len(cuvinte_filtrate),
            "top": top_cuvinte,
            "scor": scor_sentiment,
            "stare": starea,
            "pozitive": nr_poz,
            "negative": nr_neg
        }