# Reporte — Ejercicios Clase 2
**Análisis de Datos | UTN**  
**Dataset:** EPH (Encuesta Permanente de Hogares) — 3er trimestre 2024  
**Fuente:** INDEC — https://www.indec.gob.ar

---

## Ejercicio 1 — Carga del dataset

Se abrió el archivo `usu_individual_T324.txt` con `pandas.read_csv()`, usando `;` como separador de columnas.

```
Dataset cargado correctamente.
```

---

## Ejercicio 2 — Análisis del DataFrame

### 2A. ¿Cuántas columnas tiene?

```
El DataFrame tiene 235 columnas.
```

---

### 2B. ¿Cuántas filas tiene?

```
El DataFrame tiene 47564 filas.
Esto equivale a 47564 personas encuestadas en el trimestre.
```

---

### 2C. ¿Qué tipos de columnas tiene?

**Resumen por tipo:**

```
float64    148
int64       81
str          6
```

> La mayoría de las variables son numéricas codificadas: `int64` para variables categóricas enteras (sexo, región, nivel educativo) y `float64` para variables que admiten valores faltantes (`NaN`). Solo 6 columnas son texto (`str`): `CODUSU`, `MAS_500`, `CH05`, `PP09A_ESP`, `PP09C_ESP` e `IPCF`.

**Información general del DataFrame (`df.info()`):**

```
<class 'pandas.DataFrame'>
RangeIndex: 47564 entries, 0 to 47563
Columns: 235 entries, CODUSU to V22_03_M
dtypes: float64(148), int64(81), str(6)
memory usage: 85.3 MB
```

**Detalle completo por columna:**

| Columna | Tipo |
|---|---|
| CODUSU | str |
| ANO4 | int64 |
| TRIMESTRE | int64 |
| NRO_HOGAR | int64 |
| COMPONENTE | int64 |
| H15 | int64 |
| REGION | int64 |
| MAS_500 | str |
| AGLOMERADO | int64 |
| PONDERA | int64 |
| CH03 | int64 |
| CH04 | int64 |
| CH05 | str |
| CH06 | int64 |
| CH07 | int64 |
| CH08 | int64 |
| CH09 | int64 |
| CH10 | int64 |
| CH11 | int64 |
| CH12 | int64 |
| CH13 | int64 |
| CH14 | float64 |
| CH15 | int64 |
| CH15_COD | float64 |
| CH16 | int64 |
| CH16_COD | float64 |
| NIVEL_ED | int64 |
| ESTADO | int64 |
| CAT_OCUP | int64 |
| CAT_INAC | int64 |
| IMPUTA | float64 |
| PP02C1 | int64 |
| PP02C2 | int64 |
| PP02C3 | int64 |
| PP02C4 | int64 |
| PP02C5 | int64 |
| PP02C6 | int64 |
| PP02C7 | int64 |
| PP02C8 | int64 |
| PP02E | int64 |
| PP02H | int64 |
| PP02I | int64 |
| PP03C | float64 |
| PP03D | float64 |
| PP3E_TOT | float64 |
| PP3F_TOT | float64 |
| PP03G | float64 |
| PP03H | float64 |
| PP03I | float64 |
| PP03J | float64 |
| INTENSI | float64 |
| PP04A | float64 |
| PP04B_COD | float64 |
| PP04B1 | float64 |
| PP04B2 | float64 |
| PP04B3_MES | float64 |
| PP04B3_ANO | float64 |
| PP04B3_DIA | float64 |
| PP04C | float64 |
| PP04C99 | float64 |
| PP04D_COD | float64 |
| PP04G | float64 |
| PP05B2_MES | float64 |
| PP05B2_ANO | float64 |
| PP05B2_DIA | float64 |
| PP05C_1 | float64 |
| PP05C_2 | float64 |
| PP05C_3 | float64 |
| PP05E | float64 |
| PP05F | float64 |
| PP05H | float64 |
| PP06A | float64 |
| PP06C | float64 |
| PP06D | float64 |
| PP06E | float64 |
| PP06H | float64 |
| PP07A | float64 |
| PP07C | float64 |
| PP07D | float64 |
| PP07E | float64 |
| PP07F1 | float64 |
| PP07F2 | float64 |
| PP07F3 | float64 |
| PP07F4 | float64 |
| PP07F5 | float64 |
| PP07G1 | float64 |
| PP07G2 | float64 |
| PP07G3 | float64 |
| PP07G4 | float64 |
| PP07G_59 | float64 |
| PP07H | float64 |
| PP07I | float64 |
| PP07J | float64 |
| PP07K | float64 |
| PP08D1 | float64 |
| PP08D4 | float64 |
| PP08F1 | float64 |
| PP08F2 | float64 |
| PP08J1 | float64 |
| PP08J2 | float64 |
| PP08J3 | float64 |
| PP09A | float64 |
| PP09A_ESP | str |
| PP09B | float64 |
| PP09C | float64 |
| PP09C_ESP | str |
| PP10A | float64 |
| PP10C | float64 |
| PP10D | float64 |
| PP10E | float64 |
| PP11A | float64 |
| PP11B_COD | float64 |
| PP11B1 | float64 |
| PP11B2_MES | float64 |
| PP11B2_ANO | float64 |
| PP11B2_DIA | float64 |
| PP11C | float64 |
| PP11C99 | float64 |
| PP11D_COD | float64 |
| PP11G_ANO | float64 |
| PP11G_MES | float64 |
| PP11G_DIA | float64 |
| PP11L | float64 |
| PP11L1 | float64 |
| PP11M | float64 |
| PP11N | float64 |
| PP11O | float64 |
| PP11P | float64 |
| PP11Q | float64 |
| PP11R | float64 |
| PP11S | float64 |
| PP11T | float64 |
| P21 | int64 |
| DECOCUR | int64 |
| IDECOCUR | float64 |
| RDECOCUR | int64 |
| GDECOCUR | float64 |
| PDECOCUR | float64 |
| ADECOCUR | int64 |
| PONDIIO | int64 |
| TOT_P12 | int64 |
| P47T | float64 |
| DECINDR | int64 |
| IDECINDR | float64 |
| RDECINDR | int64 |
| GDECINDR | float64 |
| PDECINDR | float64 |
| ADECINDR | int64 |
| PONDII | int64 |
| V2_02_M | int64 |
| V2_03_M | int64 |
| V3_M | int64 |
| V4_M | int64 |
| V5_03_M | int64 |
| V8_M | int64 |
| V9_M | int64 |
| V10_M | int64 |
| V11_02_M | int64 |
| V12_M | int64 |
| V18_M | int64 |
| V19_AM | int64 |
| T_VI | int64 |
| ITF | int64 |
| DECIFR | int64 |
| IDECIFR | float64 |
| RDECIFR | int64 |
| GDECIFR | float64 |
| PDECIFR | float64 |
| ADECIFR | int64 |
| IPCF | str |
| DECCFR | int64 |
| IDECCFR | float64 |
| RDECCFR | int64 |
| GDECCFR | float64 |
| PDECCFR | float64 |
| ADECCFR | int64 |
| PONDIH | int64 |
| EMPLEO | float64 |
| SECTOR | float64 |
| PP02A | int64 |
| PP02B | int64 |
| PP02D | int64 |
| PP02F | int64 |
| PP02G | int64 |
| P_DECCF | float64 |
| P_RDECCF | float64 |
| P_GDECCF | float64 |
| P_PDECCF | float64 |
| P_IDECCF | float64 |
| P_ADECCF | float64 |
| PP03K | float64 |
| PP04A1 | float64 |
| PP05B3 | float64 |
| PP05I | float64 |
| PP05J | float64 |
| PP05K | float64 |
| PP06E1 | float64 |
| PP06K | float64 |
| PP06K_SEM | float64 |
| PP06K_MES | float64 |
| PP06L | float64 |
| PP07B1_01 | float64 |
| PP07F1_1 | float64 |
| PP07F1_2 | float64 |
| PP07F1_3 | float64 |
| PP07I2 | float64 |
| PP07I3 | float64 |
| PP07I4 | float64 |
| PP07L | float64 |
| PP07M | float64 |
| PP08G | float64 |
| PP08G_DSEM | float64 |
| PP08G_DMES | float64 |
| PP08H | float64 |
| PP10B1 | float64 |
| PP10B2 | float64 |
| PP10B3 | float64 |
| PP10B4 | float64 |
| PP10B5 | float64 |
| PP10B6 | float64 |
| PP10B7 | float64 |
| PP10B8 | float64 |
| PP10B9 | float64 |
| PP10B10 | float64 |
| PP11L2 | float64 |
| V2_01_M | int64 |
| V5_01_M | int64 |
| V5_02_M | int64 |
| V11_01_M | int64 |
| V21_01_M | int64 |
| V22_01_M | int64 |
| V21_02_M | int64 |
| V22_02_M | int64 |
| V21_03_M | int64 |
| V22_03_M | int64 |

---

## Ejercicio 3 — Detección de columna índice

Se recorrieron las 235 columnas buscando aquellas cuyos valores sean únicos por fila (`nunique() == total de filas`). Una columna con esa propiedad puede funcionar como índice.

```
Columnas con valores únicos por fila (candidatas a índice): []
→ Ninguna columna tiene valores únicos por fila: el dataset no tiene una columna índice individual.
```

> El dataset no tiene una columna índice individual. Ninguna columna sola identifica de forma única a cada persona encuestada. La identidad de cada fila en la EPH está dada por la combinación de tres campos: `CODUSU` (vivienda) + `NRO_HOGAR` (hogar dentro de la vivienda) + `COMPONENTE` (persona dentro del hogar).
