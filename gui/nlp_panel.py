import tkinter as tk
import customtkinter as ctk
from algorithms.nlp_engine import NLPEngine

class NLPPanel(ctk.CTkFrame):
    def __init__(self, parent, consola_callback, roz_color):
        super().__init__(parent, fg_color="transparent")
        self.consola = consola_callback
        self.ROZ_NEON = roz_color
        self.engine = NLPEngine()

        # Titlu Secțiune principală
        ctk.CTkLabel(self, text="Analiză de Text pe Bază de Dicționare Multiple", 
                     font=ctk.CTkFont(size=16, weight="bold"), text_color=self.ROZ_NEON).pack(pady=(10, 15))

        # --- ZONA DE INTRODUCERE TEXT ---
        self.txt_input = ctk.CTkTextbox(self, height=140, font=("Arial", 13), 
                                        fg_color="#0f0812", border_color=self.ROZ_NEON, border_width=1)
        self.txt_input.insert("0.0", "Introdu textul aici pentru analiza de sentiment... Acest sistem inteligent este excelent, rapid si foarte bun.")
        self.txt_input.pack(fill="x", padx=20, pady=5)

        # Butonul de Acțiune principal
        self.btn_analiza = ctk.CTkButton(self, text="Analizează Text 🌸", fg_color=self.ROZ_NEON, 
                                        hover_color="#db2777", font=ctk.CTkFont(size=12, weight="bold"), 
                                        height=32, command=self.executa_analiza)
        self.btn_analiza.pack(pady=15)

        # --- PANEL REZULTATE ESTETIC (GRID CARDURI) ---
        self.rez_frame = ctk.CTkFrame(self, fg_color="#1e1124", border_color="#2d1b33", border_width=1, corner_radius=10)
        self.rez_frame.pack(fill="both", expand=True, padx=20, pady=(5, 15))

        # Titlu interior panou rezultate
        ctk.CTkLabel(self.rez_frame, text="📊 Rezultate Analiză Lingvistică", 
                     font=ctk.CTkFont(size=13, weight="bold"), text_color="white").pack(anchor="w", padx=20, pady=(12, 10))

        # Containerul de tip Grid pentru cele 3 carduri tematice
        self.cards_container = ctk.CTkFrame(self.rez_frame, fg_color="transparent")
        self.cards_container.pack(fill="both", expand=True, padx=15, pady=(5, 15))
        self.cards_container.columnconfigure((0, 1, 2), weight=1, uniform="equal")
        self.cards_container.rowconfigure(0, weight=1)

        self.creeaza_carduri_initiale()

    def creeaza_carduri_initiale(self):
        """Generează layout-ul de carduri gol la pornire"""
        # Card 1: Volum Date
        self.card_volum = ctk.CTkFrame(self.cards_container, fg_color="#120c14", corner_radius=8)
        self.card_volum.grid(row=0, column=0, padx=8, pady=5, sticky="nsew")
        ctk.CTkLabel(self.card_volum, text="Volum Cuvinte", font=ctk.CTkFont(size=12, weight="bold"), text_color="#c084fc").pack(pady=(12, 2))
        self.lbl_volum_val = ctk.CTkLabel(self.card_volum, text="-", font=ctk.CTkFont(size=14, weight="bold"))
        self.lbl_volum_val.pack(pady=5)

        # Card 2: Scor Sentiment (Central)
        self.card_sent = ctk.CTkFrame(self.cards_container, fg_color="#120c14", corner_radius=8)
        self.card_sent.grid(row=0, column=1, padx=8, pady=5, sticky="nsew")
        ctk.CTkLabel(self.card_sent, text="Analiză de Sentiment", font=ctk.CTkFont(size=12, weight="bold"), text_color="#c084fc").pack(pady=(12, 2))
        self.lbl_sent_val = ctk.CTkLabel(self.card_sent, text="Așteptare text...", font=ctk.CTkFont(size=14, weight="bold"), text_color="gray")
        self.lbl_sent_val.pack(pady=5)

        # Card 3: Top Cuvinte Cheie
        self.card_cheie = ctk.CTkFrame(self.cards_container, fg_color="#120c14", corner_radius=8)
        self.card_cheie.grid(row=0, column=2, padx=8, pady=5, sticky="nsew")
        ctk.CTkLabel(self.card_cheie, text="Cuvinte Cheie Detectate", font=ctk.CTkFont(size=12, weight="bold"), text_color="#c084fc").pack(pady=(12, 2))
        self.lbl_cheie_val = ctk.CTkLabel(self.card_cheie, text="-", font=ctk.CTkFont(size=11), justify="left")
        self.lbl_cheie_val.pack(pady=5, padx=10)

    def executa_analiza(self):
        text = self.txt_input.get("0.0", tk.END).strip()
        if not text: 
            return
        
        res = self.engine.analizeaza_text(text)
        self.consola("[+] Analiză NLP terminată.")

        # Update Card 1: Volum text
        text_volum = f"Total: {res['total']}\nUtile: {res['curatate']}\n(Fără Stop-words)"
        self.lbl_volum_val.configure(text=text_volum)

        # Update Card 2: Stare sentiment dinamică în funcție de scor
        culoare_stare = "#10b981" if res['stare'] == "POZITIV" else ("#ef4444" if res['stare'] == "NEGATIV" else self.ROZ_NEON)
        text_sentiment = f"Stare: {res['stare']}\nScor: {res['scor']}\n\n[ Pozitive: {res['pozitive']} | Negative: {res['negative']} ]"
        self.lbl_sent_val.configure(text=text_sentiment, text_color="white")
        # Forțăm eticheta cu starea principală să iasă în evidență prin culoarea dedicată
        
        # Update Card 3: Cuvinte cheie
        if res['top']:
            text_cheie = "\n".join([f"• '{cuv}' apărut de {nr} ori" for cuv, nr in res['top']])
        else:
            text_cheie = "Niciun cuvânt\nsemnificativ găsit."
        self.lbl_cheie_val.configure(text=text_cheie)