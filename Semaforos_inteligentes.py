import tkinter as tk
from tkinter import ttk

# Reglas del agente
reglasTrafico = {
    'luz-roja': 'detener-vehiculos',
    'luz-amarilla': 'precaucion-reducir-velocidad',
    'luz-verde': 'permitir-paso',
    'peaton-en-cruce': 'activar-luz-roja',
    'trafico-alto': 'aumentar-tiempo-luz-verde',
    'via-libera': 'mantener-sin-cambios'
}

class SemaforoInteligente:
    def __init__(self, reglas):
        self.reglas = reglas
        self.memoria = {
            'ultima_accion': None,
            'contador_verde': 0
        }

    def actuar(self, percepcion):
        if percepcion in self.reglas:
            accion = self.reglas[percepcion]
        else:
            return "No comprender"

        # Memoria → Extender verde
        if percepcion == 'trafico-alto':
            self.memoria['contador_verde'] += 1
            if self.memoria['contador_verde'] >= 3:
                accion = 'extender-luz-verde'
        else:
            self.memoria['contador_verde'] = 0

        # Memoria → Transición verde → amarillo → rojo
        if percepcion == 'peaton-en-cruce' and self.memoria['ultima_accion'] == 'permitir-paso':
            accion = 'cambiar-a-amarillo-antes-de-rojo'

        self.memoria['ultima_accion'] = accion
        return accion


# ==============================
#       INTERFAZ GRÁFICA
# ==============================

semaforo = SemaforoInteligente(reglasTrafico)

def enviar_percepcion(percepcion):
    accion = semaforo.actuar(percepcion)
    etiqueta_accion.config(text=f"Acción: {accion}")
    etiqueta_memoria.config(text=f"Memoria: {semaforo.memoria}")

# Ventana
ventana = tk.Tk()
ventana.title("Semáforo Inteligente - Agente Reactivo")
ventana.geometry("450x350")
ventana.resizable(False, False)

# Etiqueta principal
title = tk.Label(ventana, text="Semáforo Inteligente ", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Botones de percepciones
frame_botones = tk.Frame(ventana)
frame_botones.pack()

percepciones = [
    ("Luz Roja", "luz-roja"),
    ("Luz Amarilla", "luz-amarilla"),
    ("Luz Verde", "luz-verde"),
    ("Peatón en Cruce", "peaton-en-cruce"),
    ("Tráfico Alto", "trafico-alto"),
    ("Vía Libre", "via-libera")
]

for texto, valor in percepciones:
    ttk.Button(frame_botones, text=texto, width=20,
               command=lambda v=valor: enviar_percepcion(v)).pack(pady=3)

# Etiquetas de salida
etiqueta_accion = tk.Label(ventana, text="Acción: ---", font=("Arial", 12))
etiqueta_accion.pack(pady=10)

etiqueta_memoria = tk.Label(ventana, text="Memoria: ---", font=("Arial", 10))
etiqueta_memoria.pack(pady=10)

ventana.mainloop()
