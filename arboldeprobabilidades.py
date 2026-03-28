import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx

# cargar datos
df = pd.read_csv("data/habitos_estudiantes.csv")

# eventos
A = df["horas_sueno"] > 7
B = df["actividad_fisica_semana"] >= 3
C = df["alimentacion"] == "Saludable"

# probabilidades
P_A = A.mean()
P_notA = 1 - P_A

P_B_A = B[A].mean()
P_notB_A = 1 - P_B_A

P_B_notA = B[~A].mean()
P_notB_notA = 1 - P_B_notA

# crear grafo
G = nx.DiGraph()

# nodos
G.add_node("Inicio")
G.add_node("A\nSueño >7h")
G.add_node("¬A\nSueño ≤7h")
G.add_node("B|A\nAct ≥3h")
G.add_node("¬B|A")
G.add_node("B|¬A")
G.add_node("¬B|¬A")

# conexiones
G.add_edge("Inicio", "A\nSueño >7h", weight=round(P_A,3))
G.add_edge("Inicio", "¬A\nSueño ≤7h", weight=round(P_notA,3))

G.add_edge("A\nSueño >7h", "B|A\nAct ≥3h", weight=round(P_B_A,3))
G.add_edge("A\nSueño >7h", "¬B|A", weight=round(P_notB_A,3))

G.add_edge("¬A\nSueño ≤7h", "B|¬A", weight=round(P_B_notA,3))
G.add_edge("¬A\nSueño ≤7h", "¬B|¬A", weight=round(P_notB_notA,3))

# posiciones para que parezca árbol
pos = {
"Inicio": (0,0),

"A\nSueño >7h": (-2,-2),
"¬A\nSueño ≤7h": (2,-2),

"B|A\nAct ≥3h": (-3,-4),
"¬B|A": (-1,-4),

"B|¬A": (1,-4),
"¬B|¬A": (3,-4)
}

# dibujar nodos
nx.draw(G, pos, with_labels=True, node_size=3000, node_color="lightblue", font_size=9)

# etiquetas de probabilidad
edge_labels = nx.get_edge_attributes(G,'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

plt.title("Árbol de Probabilidades de Hábitos Saludables")
plt.show()