import tkinter as tk
import customtkinter as ctk
import os
from PIL import Image, ImageTk
from gui.tsp_panel import TSPPanel
from gui.nlp_panel import NLPPanel

class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Pink TSP & NLP")
        self.geometry("1280x720")
        
        # Culori personalizate temă roz
        self.ROZ_NEON = "#ec4899"
        self.ROZ_HOVER = "#db2777"
        self.BG_SIDEBAR = "#1e1124" # Violet-roz foarte închis pentru sidebar

        # Sidebar Control Stânga
        self.sidebar = ctk.CTkFrame(self, width=280, corner_radius=0, fg_color=self.BG_SIDEBAR)
        self.sidebar.pack(side="left", fill="y")
        
        # Content Panel
        self.content = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.content.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        self.init_sidebar_elements()
        
        self.tsp_panel = TSPPanel(self.content, self.scrie_in_consola, self.ROZ_NEON, self.ROZ_HOVER)
        self.nlp_panel = NLPPanel(self.content, self.scrie_in_consola, self.ROZ_NEON)
        
        self.tsp_panel.pack(fill="both", expand=True)

    def init_sidebar_elements(self):
        ctk.CTkLabel(self.sidebar, text="Mod Operare", font=ctk.CTkFont(size=16, weight="bold"), text_color=self.ROZ_NEON).pack(pady=(20,5), anchor="w", padx=20)
        
        self.var_mod = tk.StringVar(value="TSP")
        self.r1 = ctk.CTkRadioButton(self.sidebar, text="Drone Routing (TSP)", variable=self.var_mod, value="TSP", command=self.comuta_panouri, fg_color=self.ROZ_NEON, hover_color=self.ROZ_HOVER)
        self.r1.pack(anchor="w", padx=30, pady=5)
        self.r2 = ctk.CTkRadioButton(self.sidebar, text="Text Analysis (NLP)", variable=self.var_mod, value="NLP", command=self.comuta_panouri, fg_color=self.ROZ_NEON, hover_color=self.ROZ_HOVER)
        self.r2.pack(anchor="w", padx=30, pady=5)
        
        ctk.CTkLabel(self.sidebar, text="Status Execuție:", font=ctk.CTkFont(size=12, weight="bold"), text_color="white").pack(pady=(30,5), anchor="w", padx=20)
        
        # Consola acum scrie cu Roz Neon pe fundal negru
        self.txt_consola = tk.Text(self.sidebar, bg="#0f0712", fg="#f472b6", bd=0, font=("Consolas", 10), width=32, height=18, insertbackground="white")
        self.txt_consola.pack(padx=15, pady=5, fill="x")
        self.scrie_in_consola("[*] Aplicație pornită în Pink Mode.\n[*] Gata de calcule.")

        self.btn_team = ctk.CTkButton(self.sidebar, text="Informații echipă 🌸", fg_color="#371d3d", hover_color=self.ROZ_HOVER, border_color=self.ROZ_NEON, border_width=1, command=self.deschide_fereastra_echipa)
        self.btn_team.pack(side="bottom", fill="x", padx=20, pady=20)

    def comuta_panouri(self):
        if self.var_mod.get() == "TSP":
            self.nlp_panel.pack_forget()
            self.tsp_panel.pack(fill="both", expand=True)
        else:
            self.tsp_panel.pack_forget()
            self.nlp_panel.pack(fill="both", expand=True)

    def scrie_in_consola(self, text):
        self.txt_consola.insert(tk.END, f"\n{text}")
        self.txt_consola.see(tk.END)

    def deschide_fereastra_echipa(self):
        win = ctk.CTkToplevel(self)
        win.title("Despre Echipă")
        win.geometry("480x500")
        win.configure(fg_color="#1e1124")
        win.resizable(False, False)
        win.attributes("-topmost", True)
        
        ctk.CTkLabel(win, text="Informații Proiect & Echipă", font=ctk.CTkFont(size=18, weight="bold"), text_color=self.ROZ_NEON).pack(pady=10)
        ctk.CTkLabel(win, text="Disciplina: Inteligență Artificială | Anul: III", text_color="white").pack()
        
        cale_foto = os.path.join("assets", "team", "echipa.png")
        if os.path.exists(cale_foto):
            img = Image.open(cale_foto).resize((320, 200))
            ph = ImageTk.PhotoImage(img)
            lbl = ctk.CTkLabel(win, image=ph, text="")
            lbl.image = ph
            lbl.pack(pady=15)
        else:
            ctk.CTkLabel(win, text="[ Imaginea 'assets/team/echipa.png' ]", width=320, height=200, fg_color="#0f0712", text_color="gray").pack(pady=15)
            
        f_inf = ctk.CTkFrame(win, fg_color="transparent")
        f_inf.pack(fill="x", padx=40, pady=10)
        ctk.CTkLabel(f_inf, text="• Membru 1: Pahomi Emilia Gr. 3133b", font=ctk.CTkFont(weight="bold"), text_color="white", anchor="w").pack(fill="x")
        ctk.CTkLabel(f_inf, text="• Membru 2: Buruian Miruna Gr. 3133b", font=ctk.CTkFont(weight="bold"), text_color="white", anchor="w").pack(fill="x", pady=10)