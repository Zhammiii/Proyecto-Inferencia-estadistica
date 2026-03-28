import pandas as pd

# Cargar dataset
df = pd.read_csv("data/habitos_estudiantes.csv")

# Definir eventos
A = df["horas_sueno"] > 7
B = df["actividad_fisica_semana"] >= 3
C = df["alimentacion"] == "Saludable"

# Probabilidades
P_A = A.mean()
P_B = B.mean()
P_C = C.mean()

# Intersección
P_A_inter_B = (A & B).mean()

# Unión
P_A_union_B = (A | B).mean()

# Mostrar resultados
print("Probabilidad de dormir más de 7 horas P(A):", round(P_A,3))
print("Probabilidad de hacer ejercicio al menos 3 días P(B):", round(P_B,3))
print("Probabilidad de alimentación saludable P(C):", round(P_C,3))
print("Probabilidad de cumplir ambas condiciones P(A y B):", round(P_A_inter_B,3))
print("Probabilidad de cumplir al menos una condición P(A o B):", round(P_A_union_B,3))