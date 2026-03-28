import pandas as pd
import random

# cantidad de estudiantes
n = 100

nombres = ["Ana","Juan","Sofía","Pedro","Camila","Diego","Valentina","Lucas","Martina","Tomás",
           "Daniela","Felipe","Antonia","Javier","Paula","Andrés","Isidora","Matías","Florencia","Sebastián"]

generos = ["Femenino","Masculino"]
alimentacion = ["Saludable","Poco saludable"]
estres = ["Bajo","Medio","Alto"]
bienestar = ["Bajo","Medio","Alto"]

data = []

for i in range(n):
    estudiante = {
        "nombre": random.choice(nombres),
        "genero": random.choice(generos),
        "horas_sueno": random.randint(4,10),
        "actividad_fisica_semana": random.randint(0,7),
        "alimentacion": random.choice(alimentacion),
        "nivel_estres": random.choice(estres),
        "bienestar": random.choice(bienestar)
    }
    data.append(estudiante)

df = pd.DataFrame(data)

# guardar dataset
df.to_csv("data/habitos_estudiantes.csv", index=False)
df.to_excel('data/habitos.xlsx')

print("Dataset generado y guardado como habitos_estudiantes.csv")
print(df.head())