import tkinter as tk
import customtkinter as ctk
from utils.data_manager import genereaza_harta, calculeaza_matrice_adiacenta, salveaza_set_date, incarca_set_date, listeaza_fisiere_salvate
from utils.plotter import genereaza_grafic_cost_curent, genereaza_scatter_benchmark
from algorithms.backtracking import rezolva_bkt
from algorithms.nearest_neighbour import rezolva_greedy
from algorithms.genetic import rezolva_ga
from algorithms.simulated_annealing import rezolva_sa
from algorithms.hill_climbing import rezolva_hill_climbing
from PIL import Image, ImageTk
import os
import time

class TSPPanel(ctk.CTkFrame):
    def __init__(self, parent, consola_callback, roz_color, hover_color):
        super().__init__(parent, fg_color="transparent")
        self.consola = consola_callback
        self.ROZ_NEON = roz_color
        self.ROZ_HOVER = hover_color
        
        self.noduri = {}
        self.matrice = {}
        self.istoric_sesiune = []
        self.id_rulare = 1
        self.nume_fisier_curent = "random_10_noduri.json"

        # FIX STRUCTURAL: Inițializăm obligatoriu atributele de cale aici!
        self.cale_act_bara = ""
        self.cale_act_scatter = ""

        # Structură stânga/dreapta
        self.stanga = ctk.CTkFrame(self, width=240, fg_color="#1e1124")
        self.stanga.pack(side="left", fill="y", padx=(0, 5), pady=5)
        
        self.dreapta = ctk.CTkFrame(self, fg_color="transparent")
        self.dreapta.pack(side="right", fill="both", expand=True, padx=(5, 0), pady=5)

        self.init_control_panel()
        self.init_visualization_panel()


    def init_control_panel(self):
        ctk.CTkLabel(self.stanga, text="Configurare TSP", font=ctk.CTkFont(size=14, weight="bold"), text_color=self.ROZ_NEON).pack(pady=10)
        
        ctk.CTkLabel(self.stanga, text="Algoritm:", text_color="white").pack(anchor="w", padx=15)
        self.combo_alg = ctk.CTkComboBox(self.stanga, values=["BKT (Backtracking)", "NN (Nearest Neighbor)", "Genetic Algorithm (GA)", "Simulated Annealing (SA)", "Hill Climbing"], command=self.schimba_parametri_dinamici)
        self.combo_alg.pack(fill="x", padx=15, pady=5)

        # Container pentru parametrizare dinamică (GA / SA)
        self.frame_dinamic = ctk.CTkFrame(self.stanga, fg_color="transparent")
        self.frame_dinamic.pack(fill="x", padx=15, pady=5)
        
        ctk.CTkLabel(self.stanga, text="Număr noduri noi:", text_color="white").pack(anchor="w", padx=15, pady=(5,0))
        self.entry_noduri = ctk.CTkEntry(self.stanga, fg_color="#120c14", border_color=self.ROZ_NEON)
        self.entry_noduri.insert(0, "10")
        self.entry_noduri.pack(fill="x", padx=15, pady=5)

        ctk.CTkButton(self.stanga, text="Generează Hartă Nouă", fg_color="#371d3d", hover_color=self.ROZ_HOVER, border_color=self.ROZ_NEON, border_width=1, command=self.actiune_generare).pack(fill="x", padx=15, pady=5)
        
        ctk.CTkLabel(self.stanga, text="Set Date / Încarcă:", text_color="white").pack(anchor="w", padx=15, pady=(10,0))
        self.combo_fisiere = ctk.CTkComboBox(self.stanga, values=listeaza_fisiere_salvate() if listeaza_fisiere_salvate() else ["Niciun fișier"])
        self.combo_fisiere.pack(fill="x", padx=15, pady=5)
        
        ctk.CTkButton(self.stanga, text="Încarcă Hartă", fg_color="#371d3d", hover_color=self.ROZ_HOVER, border_color=self.ROZ_NEON, border_width=1, command=self.actiune_incarcare).pack(fill="x", padx=15, pady=5)

        self.btn_run = ctk.CTkButton(self.stanga, text="Rulează Algoritm 🚀", fg_color=self.ROZ_NEON, hover_color=self.ROZ_HOVER, font=ctk.CTkFont(weight="bold"), command=self.ruleaza_algoritm_selectat)
        self.btn_run.pack(fill="x", padx=15, pady=25)
        
        self.schimba_parametri_dinamici("BKT (Backtracking)")

    def init_visualization_panel(self):
        # Canvas-ul superior pentru vizualizarea traseului dronei pe hartă
        self.canvas = tk.Canvas(self.dreapta, bg="#141416", highlightthickness=1, highlightbackground="#2d1b33")
        self.canvas.pack(fill="both", expand=True, pady=(0, 6))
        
        # PANOU INFERIOR - Acum conține doar tabelul mărit și butoanele de ferestre
        self.panou_jos = ctk.CTkFrame(self.dreapta, fg_color="#1e1124", corner_radius=8)
        self.panou_jos.pack(fill="x", side="bottom", pady=(2, 5))

        # Bară superioară pentru titlu și butoane de control grafice
        self.header_frame = ctk.CTkFrame(self.panou_jos, fg_color="transparent", height=40)
        self.header_frame.pack(fill="x", padx=15, pady=(8, 4))
        
        ctk.CTkLabel(self.header_frame, text="Benchmark Sesiune (Cost vs Timp)", font=ctk.CTkFont(size=13, weight="bold"), text_color="white").pack(side="left")
        
        # Butonul Curăță tabel (poziționat în extrema dreaptă)
        self.btn_clear = ctk.CTkButton(self.header_frame, text="Curăță Date", fg_color=self.ROZ_NEON, hover_color=self.ROZ_HOVER, width=80, height=26, font=ctk.CTkFont(size=11, weight="bold"), command=self.curata_benchmark)
        self.btn_clear.pack(side="right", padx=(5, 0))
        
        # Buton pop-up pentru Scatter Plot (Benchmark global)
        self.btn_pop_scatter = ctk.CTkButton(self.header_frame, text="Grafic Benchmark 📊", fg_color="#371d3d", hover_color=self.ROZ_HOVER, border_color=self.ROZ_NEON, border_width=1, width=130, height=26, font=ctk.CTkFont(size=11), command=self.deschide_pop_scatter)
        self.btn_pop_scatter.pack(side="right", padx=5)

        # Buton pop-up pentru Bar Chart (Algoritmul curent)
        self.btn_pop_bara = ctk.CTkButton(self.header_frame, text="Grafic Cost Curent 📈", fg_color="#371d3d", hover_color=self.ROZ_HOVER, border_color=self.ROZ_NEON, border_width=1, width=130, height=26, font=ctk.CTkFont(size=11), command=self.deschide_pop_bara)
        self.btn_pop_bara.pack(side="right", padx=5)

        # Capul de tabel aliniat
        header_text = f"{'#':<6}{'Algoritm':<14}{'Set Date de Lucru':<28}{'Cost Final':<16}{'Timp Execuție':<10}"
        self.lbl_coloane = ctk.CTkLabel(self.panou_jos, text=header_text, font=ctk.CTkFont(family="Consolas", size=11, weight="bold"), text_color="#c084fc", anchor="w")
        self.lbl_coloane.pack(fill="x", padx=18, pady=(4, 2))

        # MODIFICARE: Am mărit înălțimea tabelului (height=12) pentru a ocupa tot spațiul eliberat de grafice
        self.txt_tabel = tk.Text(self.panou_jos, bg="#0f0812", fg="#f472b6", bd=0, font=("Consolas", 11), height=12, wrap="none", padx=10, pady=5)
        self.txt_tabel.pack(fill="x", padx=15, pady=(2, 12))
        self.txt_tabel.configure(state="disabled")

    def schimba_parametri_dinamici(self, alg_nume):
        for w in self.frame_dinamic.winfo_children(): w.destroy()
        if "Genetic" in alg_nume:
            self.param_ga = ctk.CTkEntry(self.frame_dinamic, fg_color="#120c14", border_color=self.ROZ_NEON, placeholder_text="Gen,Pop,Mut")
            self.param_ga.insert(0, "200,100,0.05")
            self.param_ga.pack(fill="x", pady=2)
        elif "Simulated" in alg_nume:
            self.param_sa = ctk.CTkEntry(self.frame_dinamic, fg_color="#120c14", border_color=self.ROZ_NEON, placeholder_text="Temp,Alpha")
            self.param_sa.insert(0, "1000,0.95")
            self.param_sa.pack(fill="x", pady=2)

    def deseneaza_noduri(self):
        self.canvas.delete("all")
        if not self.noduri: return
        for n_id, coord in self.noduri.items():
            x, y = coord["x"], coord["y"]
            r = 6
            # START (Nodul 0) e Roșu, restul sunt Verzi luminoase ca în imaginea ta
            culoare = "#ef4444" if n_id == "0" else "#10b981"
            self.canvas.create_oval(x-r, y-r, x+r, y+r, fill=culoare, outline="white", width=1)
            self.canvas.create_text(x, y-14, text=f"{n_id}", fill="white", font=("Arial", 9, "bold"))
            if n_id == "0":
                self.canvas.create_text(x, y+15, text="START", fill="#ef4444", font=("Arial", 8, "bold"))

    def deseneaza_traseu(self, traseu):
        self.deseneaza_noduri()
        if not traseu: return
        for i in range(len(traseu)-1):
            n1, n2 = traseu[i], traseu[i+1]
            x1, y1 = self.noduri[n1]["x"], self.noduri[n1]["y"]
            x2, y2 = self.noduri[n2]["x"], self.noduri[n2]["y"]
            # Linie de legătură Roz Neon cu săgeată indicatoare de sens
            self.canvas.create_line(x1, y1, x2, y2, fill=self.ROZ_NEON, width=2, arrow=tk.LAST, arrowshape=(10,12,4))

    def actiune_generare(self):
        nr = int(self.entry_noduri.get())
        self.noduri = genereaza_harta(nr, latime_canvas=720, inaltime_canvas=380)
        self.matrice = calculeaza_matrice_adiacenta(self.noduri)
        self.nume_fisier_curent = f"random_{nr}_noduri_{int(time.time())}.json"
        salveaza_set_date(self.nume_fisier_curent, self.noduri, self.matrice)
        self.consola(f"[+] Set nou salvat structural: {self.nume_fisier_curent}")
        self.combo_fisiere.configure(values=listeaza_fisiere_salvate())
        self.combo_fisiere.set(self.nume_fisier_curent)
        self.deseneaza_noduri()

    def actiune_incarcare(self):
        f_sel = self.combo_fisiere.get()
        if f_sel and f_sel != "Niciun fișier":
            self.nume_fisier_curent = f_sel
            self.noduri, self.matrice = incarca_set_date(f_sel)
            self.consola(f"[+] S-a încărcat: {f_sel}")
            self.deseneaza_noduri()

    def ruleaza_algoritm_selectat(self):
        if not self.noduri:
            self.consola("[-] Eroare: Generați o hartă înainte de rulare!")
            return
            
        alg = self.combo_alg.get()
        alg_eticheta = "NN" if "NN" in alg else alg.split(" ")[0]
        
        # Rularea algoritmilor existenți în proiect
        from algorithms.backtracking import rezolva_bkt
        from algorithms.nearest_neighbour import rezolva_greedy
        from algorithms.genetic import rezolva_ga
        from algorithms.simulated_annealing import rezolva_sa
        from algorithms.hill_climbing import rezolva_hill_climbing
        
        if "BKT" in alg:
            traseu, cost, timp, evolutie = rezolva_bkt(self.matrice)
        elif "NN" in alg:
            traseu, cost, timp, evolutie = rezolva_greedy(self.matrice)
        elif "Genetic" in alg:
            p_val = self.param_ga.get().split(",")
            traseu, cost, timp, evolutie = rezolva_ga(self.matrice, int(p_val[1]), int(p_val[0]), float(p_val[2]))
        elif "Simulated" in alg:
            p_val = self.param_sa.get().split(",")
            traseu, cost, timp, evolutie = rezolva_sa(self.matrice, float(p_val[0]), float(p_val[1]))
        elif "Hill" in alg:
            traseu, cost, timp, evolutie = rezolva_hill_climbing(self.matrice)
        
        self.deseneaza_traseu(traseu)
        self.consola(f"[+] Execuție finalizată pentru {alg_eticheta}.")

        # 1. Generează fișierul de imagine pentru Bar Chart în fundal
        self.cale_act_bara = genereaza_grafic_cost_curent(self.nume_fisier_curent, alg_eticheta, cost, timp)

        # 2. Update Rând Tabel (Aliniat curat, cu lățimi ajustate la noul ecran extins)
        nume_set_scurt = self.nume_fisier_curent
        if len(nume_set_scurt) > 24:
            nume_set_scurt = nume_set_scurt[:21] + "..."
            
        line_tabel = f"{self.id_rulare:<6}{alg_eticheta:<14}{nume_set_scurt:<28}{f'{cost:.2f}':<16}{f'{timp:.4f}s':<10}\n"
        
        self.txt_tabel.configure(state="normal")
        self.txt_tabel.insert(tk.END, line_tabel)
        self.txt_tabel.configure(state="disabled")
        
        # Salvare istoric sesiune pentru plotarea scatter
        self.istoric_sesiune.append({"id": self.id_rulare, "alg": alg_eticheta, "cost": cost, "timp": timp})
        self.id_rulare += 1
        
        # 3. Generează fișierul de imagine pentru Scatter Plot în fundal
        self.cale_act_scatter = genereaza_scatter_benchmark(self.istoric_sesiune)

    def curata_benchmark(self):
        """Resetează istoricul tabelului și referințele de grafice"""
        self.istoric_sesiune = []
        self.id_rulare = 1
        self.txt_tabel.configure(state="normal")
        self.txt_tabel.delete("1.0", tk.END)
        self.txt_tabel.configure(state="disabled")
        self.cale_act_bara = ""
        self.cale_act_scatter = ""
        self.consola("[*] Datele de benchmark au fost curățate.")

    def deschide_pop_bara(self):
        """Deschide graficul Bar Chart mare într-o fereastră separată dedicată"""
        if not hasattr(self, 'cale_act_bara') or not self.cale_act_bara or not os.path.exists(self.cale_act_bara):
            self.consola("[-] Nu există grafic generat! Rulează un algoritm întâi.")
            return
            
        pop_win = ctk.CTkToplevel(self)
        pop_win.title("Vizualizare Detaliată — Cost Curent")
        pop_win.geometry("860x560")
        pop_win.configure(fg_color="white") 
        pop_win.attributes("-topmost", True)
        
        img_large = Image.open(self.cale_act_bara)
        # Transmitem dimensiunile direct prin proprietatea size din ctk.CTkImage
        photo_large = ctk.CTkImage(light_image=img_large, dark_image=img_large, size=(840, 520))
        
        lbl_img = ctk.CTkLabel(pop_win, image=photo_large, text="")
        lbl_img.image = photo_large
        lbl_img.pack(padx=10, pady=10, fill="both", expand=True)

    def deschide_pop_scatter(self):
        """Deschide graficul Scatter Plot de benchmark într-o fereastră separată dedicată"""
        if not hasattr(self, 'cale_act_scatter') or not self.cale_act_scatter or not os.path.exists(self.cale_act_scatter):
            self.consola("[-] Nu există istoric în benchmark! Rulează mai mulți algoritmi.")
            return
            
        pop_win = ctk.CTkToplevel(self)
        pop_win.title("Vizualizare Detaliată — Benchmark Sesiune")
        pop_win.geometry("740x540")
        pop_win.configure(fg_color="white")
        pop_win.attributes("-topmost", True)
        
        img_large = Image.open(self.cale_act_scatter)
        photo_large = ctk.CTkImage(light_image=img_large, dark_image=img_large, size=(700, 500))
        
        lbl_img = ctk.CTkLabel(pop_win, image=photo_large, text="")
        lbl_img.image = photo_large
        lbl_img.pack(padx=10, pady=10, fill="both", expand=True)