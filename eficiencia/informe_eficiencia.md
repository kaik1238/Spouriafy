# Análisis de eficiencia (G2), respuesta teórica (G3) y ampliacion Quicksort

Resultados obtenidos ejecutando `eficiencia/experimentos.py` con semilla fija (`random.Random(42)`), midiendo con `time.perf_counter()` y repitiendo cada tamaño varias veces para calcular la media.

---

## Parte B4 obligatoria — Discusión G2

En teoría, al duplicar el tamaño de entrada (`n -> 2n`), el ratio observado `T(2n) / T(n)` debe aproximarse a:

- **O(1)**: `≈ 1.00x`
- **O(log n)**: crece muy despacio (para `n` en `[500..8000]`, `log2(2n)/log2(n) ≈ 1.11x -> 1.08x`)
- **O(n)**: `≈ 2.00x`
- **O(n log n)**: ligeramente superior a `2.00x` (`≈ 2.15x - 2.22x` en este rango)
- **O(n²)**: `≈ 4.00x`

### Experimento 1: Búsqueda secuencial vs binaria (1.000 búsquedas)

Gráfica: `eficiencia/graficas/exp1_busqueda_secuencial_vs_binaria.png`

| n | Secuencial (ms) | Binaria iter (ms) | Binaria rec (ms) | Ratio Sec | Ratio BinIter |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 500 | 11.820 | 0.560 | 0.781 | - | - |
| 1000 | 25.400 | 0.626 | 0.888 | 2.15x | 1.12x |
| 2000 | 52.148 | 0.699 | 0.987 | 2.05x | 1.12x |
| 4000 | 104.502 | 0.773 | 1.102 | 2.00x | 1.11x |
| 8000 | 204.136 | 0.832 | 1.201 | 1.95x | 1.08x |

**Discusión:**
- La **búsqueda secuencial** muestra ratios de `2.15x, 2.05x, 2.00x, 1.95x`, clavados en el `2.00x` esperado para **O(n)**.
- La **búsqueda binaria iterativa** muestra ratios de `1.12x, 1.12x, 1.11x, 1.08x`, casi idénticos al crecimiento teórico de `log2(2n)/log2(n)` para **O(log n)**.
- Para `n = 8000`, 1.000 búsquedas tardan **204.1 ms** en secuencial frente a **0.83 ms** en binaria iterativa (~**245 veces más rápida**).
- La binaria recursiva sigue la misma tendencia **O(log n)**, pero es ~1.4x más lenta que la iterativa por el coste de crear y destruir marcos de llamada en la pila de recursión.

### Experimento 2: Inserción vs Mergesort sobre `ListaDoble`

Gráfica: `eficiencia/graficas/exp2_insercion_vs_merge_lista.png`

**Datos aleatorios:**

| n | Inserción (ms) | Mergesort (ms) | Ratio Ins | Ratio Merge |
| ---: | ---: | ---: | ---: | ---: |
| 500 | 1.591 | 0.265 | - | - |
| 1000 | 6.696 | 0.580 | 4.21x | 2.19x |
| 2000 | 29.271 | 1.219 | 4.37x | 2.10x |
| 4000 | 110.263 | 2.714 | 3.77x | 2.23x |
| 8000 | 478.580 | 5.915 | 4.34x | 2.18x |

**Datos ya ordenados:**

| n | Inserción (ms) | Mergesort (ms) | Ratio Ins | Ratio Merge |
| ---: | ---: | ---: | ---: | ---: |
| 500 | 0.028 | 0.185 | - | - |
| 1000 | 0.048 | 0.356 | 1.70x | 1.93x |
| 2000 | 0.104 | 0.807 | 2.16x | 2.27x |
| 4000 | 0.203 | 1.727 | 1.96x | 2.14x |
| 8000 | 0.393 | 3.702 | 1.94x | 2.14x |

**Orden inverso:**

| n | Inserción (ms) | Mergesort (ms) | Ratio Ins | Ratio Merge |
| ---: | ---: | ---: | ---: | ---: |
| 500 | 2.926 | 0.178 | - | - |
| 1000 | 11.827 | 0.375 | 4.04x | 2.11x |
| 2000 | 43.559 | 0.779 | 3.68x | 2.08x |
| 4000 | 172.552 | 1.689 | 3.96x | 2.17x |
| 8000 | 654.938 | 3.557 | 3.80x | 2.11x |

**Discusión:**
- En **datos aleatorios** y en **orden inverso**, inserción obtiene ratios cercanos a `4.00x` (`3.68x - 4.37x`), confirmando el coste cuadrático **O(n²)**.
- En **datos ya ordenados**, inserción solo hace una comparación por nodo y no reenlaza nada: sus ratios rondan `2.00x` (**O(n)**) y para `n = 8000` tarda **0.393 ms** frente a **3.702 ms** de Mergesort (~9.4x más rápida).
- **Mergesort** mantiene ratios de `1.93x - 2.27x` en los tres casos, confirmando su complejidad **O(n log n)** independiente del orden inicial. En orden inverso con `n = 8000`, es **~184 veces más rápida** que inserción (`3.56 ms` vs `654.9 ms`).

### Experimento 3: D1 recursiva vs iterativa y límite de recursión

Gráfica: `eficiencia/graficas/exp3_d1_rec_vs_iter.png`

- Límite por defecto de Python en este entorno: `sys.getrecursionlimit() = 1000`.
- Límite exacto observado:
  - Ejecutando `experimento_3_d1_rec_vs_iter()` desde `main()`: `duracion_total_rec()` funciona hasta `n = 995` y lanza `RecursionError` en **`n = 996`**.
  - Ejecutándola directamente sin `main()` en la pila: funciona hasta `n = 996` y falla en **`n = 997`** (una llamada menos en la pila).
  - La diferencia respecto a `1000` se debe a los marcos de llamada previos del intérprete y de las funciones que invocan a `duracion_total_rec()`.

| n | Rec (µs) | Iter (µs) | Rec / Iter |
| ---: | ---: | ---: | ---: |
| 100 | 2.51 | 2.16 | 1.16x |
| 200 | 7.31 | 4.54 | 1.61x |
| 300 | 11.86 | 6.49 | 1.83x |
| 400 | 14.89 | 8.64 | 1.72x |
| 500 | 18.73 | 10.39 | 1.80x |
| 600 | 24.22 | 12.82 | 1.89x |
| 700 | 27.92 | 14.84 | 1.88x |
| 800 | 30.81 | 16.54 | 1.86x |
| 900 | 35.18 | 18.41 | 1.91x |
| 996 | 41.05 | 20.78 | 1.98x |
| 2000 | `RecursionError` | 43.73 | - |
| 4000 | `RecursionError` | 84.28 | - |
| 8000 | `RecursionError` | 160.13 | - |

**Discusión:**
- Ambas versiones tienen complejidad temporal **O(n)** (en la iterativa, pasar de `2000 -> 4000 -> 8000` multiplica por `1.93x` y `1.90x`).
- Sin embargo, la recursiva es entre **1.6x y 2.0x más lenta** por la sobrecarga de crear marcos en la pila, usa memoria auxiliar **O(n)** y no puede procesar listas largas por el límite de recursión de Python.

### Experimento 4: Insertar en medio (`ListaDoble` vs `list.insert`)

Gráfica: `eficiencia/graficas/exp4_insertar_en_medio.png`

Se mide el tiempo medio por inserción realizando 600 inserciones consecutivas en la posición central (suponiendo que ya tenemos la referencia al nodo en `ListaDoble`).

| n | ListaDoble (µs) | `list.insert` (µs) | Ratio LD | Ratio list |
| ---: | ---: | ---: | ---: | ---: |
| 500 | 0.175 | 0.069 | - | - |
| 1000 | 0.177 | 0.090 | 1.01x | 1.30x |
| 2000 | 0.171 | 0.148 | 0.97x | 1.64x |
| 4000 | 0.165 | 0.240 | 0.97x | 1.62x |
| 8000 | 0.166 | 0.413 | 1.00x | 1.72x |
| 16000 | 0.267 | 0.763 | 1.61x | 1.85x |
| 32000 | 0.170 | 1.590 | 0.64x | 2.08x |

*(Nota: el valor `0.267 µs` en `n = 16000` es un pequeño pico puntual de planificación/recolector de basura del sistema operativo; en `n = 32000` vuelve a `0.170 µs`.)*

**Discusión:**
- `ListaDoble.insertar_despues(nodo, x)` permanece prácticamente constante alrededor de `0.17 µs` (ratio `≈ 1.00x`), confirmando **O(1)** porque solo modifica cuatro referencias.
- `list.insert(n // 2, x)` en Python tiene que desplazar a la derecha aproximadamente `n / 2` referencias en memoria contigua: sus ratios tienden a `2.00x` (`1.64x -> 1.72x -> 1.85x -> 2.08x`), confirmando **O(n)**.
- Para tamaños pequeños (`n <= 2000`), `list.insert` resulta más rápida en tiempo absoluto porque el desplazamiento ocurre en C sobre memoria contigua (buena localidad de caché), mientras que a partir de `n ≈ 2500–3000` la ventaja asintótica de `ListaDoble` domina claramente (`0.170 µs` frente a `1.590 µs` en `n = 32000`, más de **9 veces más rápida**).

---

## Parte B4 obligatoria — Respuesta a G3

**Pregunta:** Si en lugar de una lista doblemente enlazada (`ListaDoble`) usáramos una **lista simplemente enlazada** (cada nodo solo tiene `sig`, sin `ant`):

1. **¿Qué coste tendrían `ANTERIOR` y `ELIMINAR`?**
   - **`ANTERIOR`**: pasaría de **O(1)** a **O(n)**. Como el nodo `actual` no guarda referencia al anterior, para retroceder hay que empezar en `primero` y avanzar hasta encontrar el nodo `aux` tal que `aux.sig is actual`.
   - **`ELIMINAR`**: pasaría también de **O(1)** a **O(n)** (para el nodo `actual` o cualquier nodo conocido). Para desenganchar un nodo hay que modificar el enlace `sig` del nodo **anterior** (`anterior.sig = nodo.sig`), y localizar ese nodo anterior exige recorrer desde `primero`. (El truco de copiar `nodo.sig.dato` y borrar `nodo.sig` no sirve en general: falla con el último nodo y corrompe referencias externas a los nodos.)

2. **¿Qué habría que guardar para que `ANTERIOR` volviera a ser O(1)?**
   - Habría que guardar una estructura auxiliar que almacene las referencias a los nodos ya visitados al avanzar hacia delante: cada vez que se ejecuta `SIGUIENTE` (o se salta al siguiente nodo), se guarda el nodo que se acaba de dejar. Al ejecutar `ANTERIOR`, basta con recuperar y retirar el último nodo guardado en **O(1)**.
   - Además, si se permite `ELIMINAR`, `IR_A` u `ORDENAR`, habría que mantener sincronizada esa estructura auxiliar (por ejemplo, invalidando o actualizando referencias si el nodo ya no está o cambió de orden).

3. **¿En qué se parece a una pila?**
   - El acceso necesario es estrictamente **LIFO** (*Last In, First Out*): el nodo al que debemos volver al pulsar `ANTERIOR` es siempre el **último** que dejamos atrás.
   - Esto coincide exactamente con las operaciones `apilar(nodo)` (al avanzar) y `desapilar()` (al retroceder) de una **Pila** en **O(1)**. Es el mismo mecanismo que usan el botón "Atrás" de un navegador web o la pila de `DESHACER` del propio reproductor.

---

## Ampliación opcional — Quicksort vs Inserción en catálogo (`list`)

Gráfica: `eficiencia/graficas/exp5_quicksort_vs_insercion_array.png`

Se implementó `quicksort_array(v, clave)` con **partición de Hoare** y elección de pivote por **mediana de tres** (`ini`, `mid`, `fin`), sin usar `sorted()` ni `list.sort()`.

- **Importante (estabilidad):** `ordenar_insercion_array` (F1) **sí es estable**, mientras que esta implementación de Quicksort **no es estable** porque los intercambios entre extremos pueden alterar el orden relativo de elementos con la misma clave.
- **Pivote mediana de tres:** evita que los casos ya ordenado e inverso degeneren en **O(n²)** y en `RecursionError` (manteniendo profundidad de recursión **O(log n)**).

**Datos aleatorios:**

| n | Inserción F1 (ms) | Quicksort (ms) | Ratio Ins | Ratio QS |
| ---: | ---: | ---: | ---: | ---: |
| 500 | 2.818 | 0.294 | - | - |
| 1000 | 11.515 | 0.625 | 4.09x | 2.13x |
| 2000 | 47.129 | 1.300 | 4.09x | 2.08x |
| 4000 | 195.662 | 2.936 | 4.15x | 2.26x |
| 8000 | 793.051 | 6.174 | 4.05x | 2.10x |

**Datos ya ordenados:**

| n | Inserción F1 (ms) | Quicksort (ms) | Ratio Ins | Ratio QS |
| ---: | ---: | ---: | ---: | ---: |
| 500 | 0.044 | 0.166 | - | - |
| 1000 | 0.088 | 0.362 | 2.02x | 2.19x |
| 2000 | 0.164 | 0.755 | 1.86x | 2.08x |
| 4000 | 0.351 | 1.652 | 2.15x | 2.19x |
| 8000 | 0.660 | 3.382 | 1.88x | 2.05x |

**Orden inverso:**

| n | Inserción F1 (ms) | Quicksort (ms) | Ratio Ins | Ratio QS |
| ---: | ---: | ---: | ---: | ---: |
| 500 | 5.088 | 0.162 | - | - |
| 1000 | 21.697 | 0.369 | 4.26x | 2.27x |
| 2000 | 90.097 | 0.795 | 4.15x | 2.16x |
| 4000 | 363.800 | 1.692 | 4.04x | 2.13x |
| 8000 | 1461.820 | 3.636 | 4.02x | 2.15x |

**Conclusión:**
- En **datos aleatorios** e **inversos**, inserción sigue **O(n²)** (`≈ 4.0x`) y Quicksort sigue **O(n log n)** (`≈ 2.1x - 2.2x`). En `n = 8000`, Quicksort es **~128 veces más rápido** en aleatorio y **~402 veces más rápido** en inverso.
- En **datos ya ordenados**, inserción mantiene su ventaja de **O(n)** (`0.66 ms` vs `3.38 ms`) y además conserva estabilidad.
