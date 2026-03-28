import pandas as pd
import numpy as np
import scipy.stats as stats

# -----------------------------
# CARGAR DATOS
# -----------------------------

df = pd.read_csv("data/habitos_estudiantes.csv")

sueno = df["horas_sueno"]
actividad = df["actividad_fisica_semana"]
alimentacion = df["alimentacion"] == "Saludable"

n = len(df)
p = alimentacion.mean()

alpha = 0.05

print("\n===================================")
print("TEST DE SIGNIFICANCIA")
print("Nivel de significancia: 0.05")
print("===================================")

# --------------------------------
# TEST 1: HORAS DE SUEÑO
# --------------------------------

print("\nTest para Horas de Sueno")

t_stat, p_val = stats.ttest_1samp(sueno, 7)

print("Hipotesis nula: media = 7 horas")
print("Estadistico t:", round(t_stat,3))
print("p-valor:", round(p_val,4))

if p_val < alpha:
    print("Resultado: Se rechaza la hipotesis nula")
else:
    print("Resultado: No se rechaza la hipotesis nula")

# --------------------------------
# TEST 2: ACTIVIDAD FISICA
# --------------------------------

print("\nTest para Actividad Fisica")

t_stat, p_val = stats.ttest_1samp(actividad, 3)

print("Hipotesis nula: media = 3 horas por semana")
print("Estadistico t:", round(t_stat,3))
print("p-valor:", round(p_val,4))

if p_val < alpha:
    print("Resultado: Se rechaza la hipotesis nula")
else:
    print("Resultado: No se rechaza la hipotesis nula")

# --------------------------------
# TEST 3: PROPORCION ALIMENTACION
# --------------------------------

print("\nTest para Alimentacion Saludable")

p0 = 0.5

z = (p - p0) / np.sqrt((p0*(1-p0))/n)

p_val = 2*(1 - stats.norm.cdf(abs(z)))

print("Hipotesis nula: proporcion = 0.5")
print("Estadistico z:", round(z,3))
print("p-valor:", round(p_val,4))

if p_val < alpha:
    print("Resultado: Se rechaza la hipotesis nula")
else:
    print("Resultado: No se rechaza la hipotesis nula")