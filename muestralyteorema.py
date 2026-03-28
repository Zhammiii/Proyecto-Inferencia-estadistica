import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# cargar dataset
df = pd.read_csv("data/habitos_estudiantes.csv")

num_muestras = 1000
tamano_muestra = 30

medias_sueno = []
medias_ejercicio = []
proporcion_alimentacion = []

for i in range(num_muestras):

    muestra = df.sample(tamano_muestra, replace=True)

    # medias muestrales
    medias_sueno.append(muestra["horas_sueno"].mean())
    medias_ejercicio.append(muestra["actividad_fisica_semana"].mean())

    # proporción alimentación saludable
    prop = (muestra["alimentacion"] == "Saludable").mean()
    proporcion_alimentacion.append(prop)


# ------------------------
# GRAFICO 1
# Sueño
# ------------------------

plt.hist(medias_sueno, bins=30)

plt.title("Distribución muestral de horas de sueño")
plt.xlabel("Media de horas de sueño")
plt.ylabel("Frecuencia")

plt.show()


# ------------------------
# GRAFICO 2
# Ejercicio
# ------------------------

plt.hist(medias_ejercicio, bins=30)

plt.title("Distribución muestral de actividad física")
plt.xlabel("Media de días de ejercicio")
plt.ylabel("Frecuencia")

plt.show()


# ------------------------
# GRAFICO 3
# Alimentación
# ------------------------

plt.hist(proporcion_alimentacion, bins=30)

plt.title("Distribución muestral de proporción de alimentación saludable")
plt.xlabel("Proporción de estudiantes saludables")
plt.ylabel("Frecuencia")

plt.show()


# Mostrar medias

print("Media poblacional horas de sueño:", round(df["horas_sueno"].mean(),3))
print("Media de medias muestrales sueño:", round(np.mean(medias_sueno),3))

print()

print("Media poblacional actividad física:", round(df["actividad_fisica_semana"].mean(),3))
print("Media de medias muestrales ejercicio:", round(np.mean(medias_ejercicio),3))

print()

print("Proporción poblacional alimentación saludable:", round((df["alimentacion"]=="Saludable").mean(),3))
print("Media de proporciones muestrales:", round(np.mean(proporcion_alimentacion),3))