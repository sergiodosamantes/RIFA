import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import random
import os
from tkinter import PhotoImage
from PIL import Image, ImageTk

BG_COLOR = "#FFFFFF"          # Fondo 
TXT_COLOR = "#000000"         # el texto 
BRAND_GREEN = "#00893d"       # el brand sea verde
BTN_COLOR = "#00893d"         # Botones verdes
BTN_HOVER = "#1d9bb2"         # Verde más oscuro 
ACCENT_COLOR = "#00893d"      # resaltar ganador

class RifaPro:
    def __init__(self, root):
        logo_icon = PhotoImage(file="logo1.png")
        self.icon_guardar = PhotoImage(file="diskette.png")
        self.root = root
        self.root.title(" Sorteo 2025 ")
        self.root.geometry("1000x700")
        self.root.iconphoto(False, logo_icon)
        self.root.config(bg=BG_COLOR)
        # Variables
        self.participantes = []
        self.partifipantesGuardados =[]
        self.ganadores = []

        self.crear_interfaz()
        
        self.root.after(200, self.intentar_carga_automatica)
        self.root.after(200, self.cargar_lista_de_ganadores)

    def crear_interfaz(self):
        self.root.update_idletasks()
        w, h = self.root.winfo_width(), self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (w // 2)
        y = (self.root.winfo_screenheight() // 2) - (h // 2)
        self.root.geometry(f'{w}x{h}+{x}+{y}')
        
        # marco
        main_frame = tk.Frame(self.root, bg=BG_COLOR)
        main_frame.pack(expand=True, fill="both", padx=50, pady=50)

        #Logo Schaeffler
        img_logo = Image.open("logo.png")
        self.logo_schaeffler = ImageTk.PhotoImage(img_logo)
        label_logo = tk.Label(main_frame, image=self.logo_schaeffler, bg=BG_COLOR)
        label_logo.pack(pady=(0,20))

        # Espacios Blanco
        tk.Label(main_frame, text="GRAN RIFA ANUAL 2025", font=("Helvetica", 32, "bold"), 
                 bg=BG_COLOR, fg=BG_COLOR).pack(pady=(0, 5), anchor="center")
        
        # título
        tk.Label(main_frame, text="GRAN RIFA ANUAL 2025", font=("Helvetica", 32, "bold"), 
                 bg=BG_COLOR, fg=TXT_COLOR).pack(pady=(0, 10), anchor="center")
        
        tk.Label(main_frame, text="¡Mucha suerte!", font=("Helvetica", 20, "italic"), 
                 bg=BG_COLOR, fg="#646464").pack(pady=(0, 20))

        self.card_frame = tk.Frame(main_frame, bg="#ffffff", bd=2, relief="flat")
        self.card_frame.pack(fill="x", pady=50, ipady=20)
        self.lbl_winner = tk.Label(self.card_frame, text="Cargando...", 
                                   font=("Courier New", 35, "bold"), 
                                   bg="#ffffff", fg=BTN_HOVER, wraplength=900)
        self.lbl_winner.pack()

        # botones
        self.btn_draw = tk.Button(main_frame, text="ESPERANDO DATOS...", 
                                  font=("Helvetica", 16, "bold"), 
                                  bg="#45475a", fg="#1e1e2e", 
                                  state="disabled", relief="flat", cursor="hand2", 
                                  command=self.iniciar_sorteo)
        self.btn_draw.pack(pady=40, ipadx=20, ipady=10)
        self.btn_finish = tk.Button(main_frame,
                                    image=self.icon_guardar,
                                    command=self.finalizar_rifa,
                                    relief="flat",
                                    cursor="hand2",
                                    state="disabled")
        self.btn_finish.pack(side="bottom", pady=10)

        self.lbl_counter = tk.Label(main_frame, text="...", font=("Arial", 10), bg=BG_COLOR, fg="#000000")
        self.lbl_counter.pack(side="bottom")



    def intentar_carga_automatica(self):
        posibles = [ "Listado Final Alex.xlsx"]
        
        archivo = None
        for f in posibles:
            if os.path.exists(f):
                archivo = f
                break
        
        if archivo:
            self.procesar_archivo(archivo)
        else:
            messagebox.showinfo("Bienvenido", "No encontré el archivo 'Rifa 2025' automáticamente.\nSelecciónalo manualemente.")
            archivo_manual = filedialog.askopenfilename(filetypes=[("Excel/CSV", "*.csv;*.xlsx")])
            if archivo_manual:
                self.procesar_archivo(archivo_manual)
            else:
                self.lbl_winner.config(text="SIN DATOS")

    def procesar_archivo(self, path):
        try:
            if path.lower().endswith('.csv'):
                try:
                    df = pd.read_csv(path, encoding='latin-1')
                except:
                    df = pd.read_csv(path, encoding='utf-8')
            else:
                df = pd.read_excel(path)

            if len(df.columns) >= 2:
                raw_names = df.iloc[:, 1].dropna().astype(str).tolist()
                self.participantes = [p.strip() for p in raw_names if len(p.strip()) > 1]
                
                archivo_ganadores = "Lista_De_Ganadores_Final.xlsx"
                
                if os.path.exists(archivo_ganadores):
                        df_gan = pd.read_excel(archivo_ganadores)
                        if not df_gan.empty:
                            previos = df_gan.iloc[:, 0].dropna().astype(str).tolist()
                            previos = [g.strip() for g in previos]
                            
                            self.ganadores = previos
                            
                            self.participantes = [p for p in self.participantes if p not in self.ganadores]
                            
                            messagebox.showinfo("Historial", f"Se detectaron {len(self.ganadores)} ganadores previos en el archivo.\nHan sido removidos de la lista de sorteo.")


                self.lbl_winner.config(text="¿LISTOS?", fg=BTN_HOVER)
                self.btn_draw.config(state="normal", text="El ganador es...", bg=BTN_COLOR)
                
                #self.lbl_counter.config(text=f"Restantes: {len(self.participantes)} | Ganadores: {len(self.ganadores)}")
                
                if not self.ganadores: 
                    #messagebox.showinfo("Éxito", f"Se cargaron {len(self.participantes)} personas.")
                    messagebox.showinfo("Éxito","Participantes Cargados.")
            else:
                messagebox.showerror("Error", "El archivo necesita al menos 2 columnas.")

        except Exception as e:
            messagebox.showerror("Error", f"No se pudo leer: {e}")

    def iniciar_sorteo(self):
        if not self.participantes:
            messagebox.showinfo("Fin", "¡Se acabaron los participantes!")
            self.finalizar_rifa()
            return
        
        self.btn_draw.config(state="disabled", text="GIRANDO...", bg="#ffe160")
        self.btn_finish.config(state="disabled")
        self.animacion_ruleta(0)

    def animacion_ruleta(self, count):
        if count < 25:
            temp_name = random.choice(self.participantes)
            self.lbl_winner.config(text=temp_name, fg="#000000")
            wait_time = 30 + (count * 18)
            self.root.after(wait_time, lambda: self.animacion_ruleta(count + 1))
        else:
            self.elegir_ganador()

    def elegir_ganador(self):
        ganador = random.choice(self.participantes)
        self.participantes.remove(ganador)
        self.ganadores.append(ganador)
        
        self.lbl_winner.config(text=ganador, fg=ACCENT_COLOR)
        #self.lbl_counter.config(text=f"Restantes: {len(self.participantes)} | Ganadores: {len(self.ganadores)}")
        
        self.btn_draw.config(state="normal", text=" SIGUIENTE PREMIO ", bg=BTN_COLOR)
        self.btn_finish.config(state="normal")

        # Guarda en excel cada que selecionas un ganador
        df_final = pd.DataFrame(self.ganadores, columns=["Ganadores de la Rifa"])
        nombre_archivo = "Lista_De_Ganadores_Final.xlsx"
        df_final.to_excel(nombre_archivo, index=False)

        self.guardar_excel()
    
    def guardar_excel(self):
            df_final = pd.DataFrame(self.ganadores, columns=["Ganadores de la Rifa"])
            nombre_archivo = "Lista_De_Ganadores_Final.xlsx"
            df_final.to_excel(nombre_archivo, index=False)
    
    def finalizar_rifa(self):
        if not self.ganadores:
            messagebox.showwarning("Vacío", "No hay ganadores para guardar.")
            return

        try:
            self.guardar_excel()
            nombre_archivo = "Lista_De_Ganadores_Final.xlsx"
            messagebox.showinfo("¡Guardado!", f"Se generó el archivo exitosamente:\n\n{nombre_archivo}\n\n(Búscalo en la misma carpeta del programa)")
            self.root.quit()
        except Exception as e:
            messagebox.showerror("Error al guardar", f"No se pudo crear el Excel:\n{e}\n\nIntenta cerrar el archivo si lo tienes abierto.")

    def cargar_lista_de_ganadores(self):
        nombre_archivo = "Lista_De_Ganadores_Final.xlsx"
        if os.path.exists(nombre_archivo):
            try:
                df = pd.read_excel(nombre_archivo, usecols=[0])  # cargar solo la primera columna
                # Aquí df tiene una o más filas pero sólo la columna 0 (la primera)
                # Si quieres pasarlo a lista por ejemplo:
                lista = df.iloc[:, 0].dropna().astype(str).tolist()
                self.partifipantesGuardados=lista
                return df  # o lista según prefieras
            except Exception as e:
                return None
        else:
            return None

if __name__ == "__main__":
    root = tk.Tk()
    app = RifaPro(root)
    root.mainloop()