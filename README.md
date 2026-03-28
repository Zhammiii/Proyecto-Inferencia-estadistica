# Proyecto M6 – Análisis de Hábitos y Bienestar en Estudiantes Universitarios

## Descripción

Este proyecto analiza la relación entre los hábitos de sueño, alimentación y actividad física y el bienestar de estudiantes universitarios.
Para ello se utiliza un dataset simulado de estudiantes universitarios y se aplican distintas herramientas estadísticas utilizando Python.

El análisis incluye cálculo de probabilidades, distribuciones estadísticas, muestreo, intervalos de confianza y pruebas de hipótesis.

---

## Hipótesis del estudio

**Hipótesis nula (H₀):**
Los hábitos de sueño, alimentación y actividad física no influyen significativamente en el bienestar de los estudiantes universitarios.

**Hipótesis alternativa (H₁):**
Los hábitos de sueño, alimentación y actividad física sí influyen significativamente en el bienestar de los estudiantes universitarios.

Nivel de significancia utilizado: **α = 0.05**

---

## Archivos del proyecto

El proyecto está dividido en varios scripts de Python, cada uno encargado de una parte del análisis:

* `dataset.py` → generación o carga del dataset de estudiantes
* `calculosdeprobabilidad.py` → cálculo de probabilidades de distintos hábitos
* `arboldeprobabilidades.py` → generación del árbol de probabilidades
* `distribucion.py` → análisis de distribuciones de probabilidad
* `muestrayteorema.py` → simulación de muestreo y aplicación del Teorema del Límite Central
* `inferenciaseintervalos.py` → cálculo de intervalos de confianza
* `testsignificancia.py` → realización del test de significancia estadística

---

## Cómo ejecutar el proyecto

Cada archivo debe ejecutarse **de forma individual**, ya que cada uno corresponde a una sección distinta del análisis estadístico.

Ejemplo de ejecución:

```bash
python dataset.py
```

Luego ejecutar los demás scripts en el siguiente orden recomendado:

```bash
python calculosdeprobabilidad.py
python arboldeprobabilidades.py
python distribucion.py
python muestrayteorema.py
python inferenciaseintervalos.py
python testsignificancia.py
```

---

## Librerías utilizadas

El proyecto fue desarrollado en **Python** utilizando las siguientes librerías:

* pandas
* numpy
* matplotlib
* scipy
* networkx

Si alguna librería no está instalada, se puede instalar con:

```bash
pip install pandas numpy matplotlib scipy networkx
```

---

## Resultados principales

Los resultados del test de significancia indican que, con un nivel de significancia de **α = 0.05**, no se encontró evidencia estadística suficiente para rechazar la hipótesis nula.

Esto significa que, según los datos analizados, no se puede afirmar estadísticamente que los hábitos de sueño, alimentación y actividad física influyan significativamente en el bienestar de los estudiantes universitarios.

---

## Conclusión

Aunque el análisis no encontró evidencia estadística significativa, el proyecto permite aplicar diferentes herramientas estadísticas para estudiar datos relacionados con hábitos de vida en estudiantes universitarios y analizar posibles relaciones con su bienestar.
