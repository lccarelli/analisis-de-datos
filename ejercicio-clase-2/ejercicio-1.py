# =============================================================================
# Ejercicios Clase 2 — Análisis de Datos | UTN
# Dataset: EPH (Encuesta Permanente de Hogares) — 3er trimestre 2024
# Fuente: INDEC — https://www.indec.gob.ar
# =============================================================================
# La EPH es una encuesta continua que releva características socioeconómicas
# de la población urbana argentina. El archivo individual contiene una fila
# por cada persona encuestada en el trimestre.
# =============================================================================

import pandas as pd

# -----------------------------------------------------------------------------
# Ejercicio 1 — Abrir la base de microdatos con pandas
# -----------------------------------------------------------------------------
# read_csv() sirve para cualquier archivo de texto delimitado, no solo .csv.
# El separador de columnas en la EPH es punto y coma (";").

encuesta_individual = pd.read_csv(
    "EPH_usu_3_Trim_2024_txt/usu_individual_T324.txt",
    sep=";",
)

print("=" * 60)
print("Dataset cargado correctamente.")
print("=" * 60)

# -----------------------------------------------------------------------------
# Ejercicio 2 — Análisis del DataFrame
# -----------------------------------------------------------------------------

# 2A — ¿Cuántas columnas tiene?
# df.columns es una lista con todos los nombres de columna, len() la cuenta.
#
# Alternativa equivalente: encuesta_individual.shape[1]
# shape devuelve una tupla con la "forma" de la tabla: (filas, columnas).
# Es como preguntar "¿qué dimensiones tiene?" — shape[0] = filas, shape[1] = columnas.
# Ejemplo: si shape es (47564, 235) → shape[1] = 235 columnas.

cantidad_de_columnas = len(encuesta_individual.columns)

print(f"\n--- 2A. Cantidad de columnas ---")
print(f"El DataFrame tiene {cantidad_de_columnas} columnas.")

# -----------------------------------------------------------------------------

# 2B — ¿Cuántas filas tiene?
# len() sobre un DataFrame cuenta sus filas,
# igual que len() sobre una lista cuenta sus elementos.
#
# Alternativa equivalente: encuesta_individual.shape[0]
# shape devuelve (filas, columnas) — shape[0] es el primer valor = cantidad de filas.
# Ejemplo: si shape es (47564, 235) → shape[0] = 47564 filas.

cantidad_de_personas_encuestadas = len(encuesta_individual)

print(f"\n--- 2B. Cantidad de filas ---")
print(f"El DataFrame tiene {cantidad_de_personas_encuestadas} filas.")
print(f"Esto equivale a {cantidad_de_personas_encuestadas} personas encuestadas en el trimestre.")

# -----------------------------------------------------------------------------

# 2C — ¿Qué tipos de columnas tiene?
print(f"\n--- 2C. Tipos de columnas ---")
tipo_de_dato_por_columna = encuesta_individual.dtypes
print("Tipo de dato por columna:")
print(tipo_de_dato_por_columna.to_string())

# value_counts() agrupa los valores iguales y los cuenta.
# Aplicado a dtypes, agrupa las columnas por tipo y cuenta cuántas hay de cada uno.
# Es equivalente a un GROUP BY + COUNT en SQL, pero sin escribir un for.
cantidad_de_columnas_por_tipo = encuesta_individual.dtypes.value_counts()
print("\nResumen — cantidad de columnas por tipo:")
print(cantidad_de_columnas_por_tipo.to_string())

# info() es el comando de diagnóstico más completo: muestra todo junto —
# cantidad de filas, columnas, tipo de cada columna y valores no nulos.
print("\nInformación general del DataFrame (df.info()):")
encuesta_individual.info()

# -----------------------------------------------------------------------------
# Ejercicio 3 — ¿Puede detectar alguna columna índice?
# -----------------------------------------------------------------------------
# El índice en pandas es la "etiqueta" que identifica cada fila.
# Por defecto es un número automático (0, 1, 2...) sin significado propio.
# Para detectar si existe una columna que funcione como índice, se busca
# una columna cuyos valores sean únicos — es decir, que no se repitan.
# nunique() cuenta cuántos valores distintos tiene una columna.
# Si nunique() == cantidad total de filas, todos los valores son únicos
# y esa columna puede funcionar como índice.

print("\n--- 3. Detección de columna índice ---")

# Una columna puede funcionar como índice si todos sus valores son únicos,
# es decir, si nunique() es igual al total de filas.
# Recorremos todas las columnas y nos quedamos con las que cumplen esa condición.

columnas_con_valores_unicos = [
    nombre_de_columna
    for nombre_de_columna in encuesta_individual.columns
    if encuesta_individual[nombre_de_columna].nunique() == cantidad_de_personas_encuestadas
]

print(f"\nColumnas con valores únicos por fila (candidatas a índice): {columnas_con_valores_unicos}")

if len(columnas_con_valores_unicos) == 0:
    print("→ Ninguna columna tiene valores únicos por fila: el dataset no tiene una columna índice individual.")
else:
    print(f"→ Se encontraron {len(columnas_con_valores_unicos)} columna(s) que pueden funcionar como índice.")
