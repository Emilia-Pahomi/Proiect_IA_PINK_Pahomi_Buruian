import customtkinter as ctk
from gui.main_window import MainWindow

# Configurare stilistică globală - Pink Cyberpunk Mode
ctk.set_appearance_mode("Dark")

# Modificăm tema implicită la pornire
if __name__ == "__main__":
    app = MainWindow()
    
    # Suprascriem culorile butoanelor și elementelor active global în toată aplicația
    app.configure(fg_color="#120c14") # Fundal foarte închis spre violet/negru
    
    app.mainloop()