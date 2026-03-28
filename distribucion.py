import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm, poisson, binom

# Cargar dataset
df = pd.read_csv("data/habitos_estudiantes.csv")

# -------------------------
# 1 Distribución Normal
# Horas de sueño
# -------------------------

media = df["horas_sueno"].mean()
desv = df["horas_sueno"].std()

# Probabilidad de dormir más de 7 horas
prob_sueno = 1 - norm.cdf(7, media, desv)

print("Probabilidad (Normal) de dormir más de 7 horas:", round(prob_sueno,3))

# gráfico
x = np.linspace(df["horas_sueno"].min(), df["horas_sueno"].max(), 100)
y = norm.pdf(x, media, desv)

plt.hist(df["horas_sueno"], bins=10, density=True)
plt.plot(x, y)

plt.title("Distribución Normal de Horas de Sueño")
plt.xlabel("Horas de sueño")
plt.ylabel("Densidad")

plt.show()


# -------------------------
# 2 Distribución Poisson
# Actividad física
# -------------------------

lam = df["actividad_fisica_semana"].mean()

# Probabilidad de hacer ejercicio exactamente 3 días
prob_ejercicio = poisson.pmf(3, lam)

print("Probabilidad (Poisson) de hacer ejercicio exactamente 3 días:", round(prob_ejercicio,3))

# gráfico
x = np.arange(0,8)
y = poisson.pmf(x, lam)

plt.bar(x,y)

plt.title("Distribución Poisson de Actividad Física")
plt.xlabel("Días de ejercicio")
plt.ylabel("Probabilidad")

plt.show()


# -------------------------
# 3 Distribución Binomial
# Alimentación
# -------------------------

p = (df["alimentacion"] == "Saludable").mean()

# probabilidad de que 10 de 20 estudiantes tengan alimentación saludable
prob_alimentacion = binom.pmf(10, 20, p)

print("Probabilidad (Binomial) de que 10 de 20 estudiantes tengan alimentación saludable:", round(prob_alimentacion,3))

# gráfico
x = np.arange(0,21)
y = binom.pmf(x, 20, p)

plt.bar(x,y)

plt.title("Distribución Binomial de Alimentación Saludable")
plt.xlabel("Número de estudiantes")
plt.ylabel("Probabilidad")

plt.show()