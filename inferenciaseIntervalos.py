import pandas as pd
import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt

# -----------------------------
# CARGAR DATOS
# -----------------------------

df = pd.read_csv("data/habitos_estudiantes.csv")

# Variables del dataset
sueno = df["horas_sueno"]
actividad = df["actividad_fisica_semana"]

# Convertimos alimentacion en variable binaria (True = saludable)
alimentacion = df["alimentacion"] == "Saludable"

n = len(df)
p = alimentacion.mean()

confianzas = [0.90, 0.95, 0.99]

# -----------------------------
# FUNCIONES
# -----------------------------

def intervalo_media(datos, confianza):
    
    n = len(datos)
    media = np.mean(datos)
    error = stats.sem(datos)
    
    t = stats.t.ppf((1 + confianza) / 2, n - 1)
    
    margen = t * error
    
    inferior = round(media - margen, 3)
    superior = round(media + margen, 3)
    
    return (inferior, superior)


def intervalo_proporcion(p, n, confianza):
    
    z = stats.norm.ppf((1 + confianza) / 2)
    
    error = np.sqrt((p * (1 - p)) / n)
    
    margen = z * error
    
    inferior = round(p - margen, 3)
    superior = round(p + margen, 3)
    
    return (inferior, superior)


# -----------------------------
# CALCULO DE INTERVALOS
# -----------------------------

intervalos_sueno = [intervalo_media(sueno, c) for c in confianzas]
intervalos_actividad = [intervalo_media(actividad, c) for c in confianzas]
intervalos_alimentacion = [intervalo_proporcion(p, n, c) for c in confianzas]

# -----------------------------
# IMPRESION FORMATEADA
# -----------------------------

print("\n==================================================")
print("INTERVALOS DE CONFIANZA - HORAS DE SUEÑO")
print("==================================================")

for c, i in zip(confianzas, intervalos_sueno):
    print(f"{int(c*100)}%: ({i[0]} , {i[1]})")

print("\n==================================================")
print("INTERVALOS DE CONFIANZA - ACTIVIDAD FÍSICA")
print("==================================================")

for c, i in zip(confianzas, intervalos_actividad):
    print(f"{int(c*100)}%: ({i[0]} , {i[1]})")

print("\n==================================================")
print("INTERVALOS DE CONFIANZA - ALIMENTACIÓN SALUDABLE")
print("==================================================")

for c, i in zip(confianzas, intervalos_alimentacion):
    print(f"{int(c*100)}%: ({i[0]} , {i[1]})")


# -----------------------------
# FUNCION PARA GRAFICOS
# -----------------------------

def graficar_intervalos(intervalos, titulo, ylabel):

    etiquetas = ["90%", "95%", "99%"]

    medias = [(i[0] + i[1]) / 2 for i in intervalos]
    errores = [(i[1] - i[0]) / 2 for i in intervalos]

    plt.figure()

    plt.errorbar(
        etiquetas,
        medias,
        yerr=errores,
        fmt='o',
        capsize=6
    )

    plt.title(titulo)
    plt.xlabel("Nivel de confianza")
    plt.ylabel(ylabel)

    plt.grid(True)

    plt.show()


# -----------------------------
# GRAFICOS
# -----------------------------

graficar_intervalos(
    intervalos_sueno,
    "Intervalos de Confianza - Horas de Sueño",
    "Horas promedio"
)

graficar_intervalos(
    intervalos_actividad,
    "Intervalos de Confianza - Actividad Física",
    "Horas por semana"
)

graficar_intervalos(
    intervalos_alimentacion,
    "Intervalos de Confianza - Alimentación Saludable",
    "Proporción"
)