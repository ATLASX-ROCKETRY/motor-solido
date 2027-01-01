# Tobera — pasos 22 a 25

Este documento diseña la **tobera**: la pieza que acelera el gas de la cámara y lo convierte en empuje. Parte de la garganta calculada en el modelo de cámara y define la relación de expansión, el perfil, el material y la masa. Con esa masa actualiza la fracción de propelente de la etapa de carcasa.

Sirve para los tres ejemplos, porque los tres tienen la misma garganta de 26.7 mm (el Finocyl, 26.5 mm).

Cálculo: `python3 scripts/tobera.py`. Todas las cuentas son fórmulas de flujo isentrópico en una dimensión. **No hay simulación.**

**Versión web:** https://atlasx-rocketry.github.io/motor-solido/ejemplos/tobera.html

## Cómo leer este documento

Cada paso es una hoja dividida en dos columnas:

- **Resolución** (izquierda): qué se calcula, con qué ecuación, qué significa cada término y el resultado.
- **Suposición y análisis** (derecha): qué se supone en esa fila, por qué se acepta y cuánto cambia el resultado si no se cumple. Solo usa lo calculado hasta ese paso.

Al final de cada paso se indica el **resultado** y qué permite calcular en el **paso siguiente**.

**Secuencia:** Datos de entrada → Paso 22 (relación de expansión) → Paso 23 (coeficiente de empuje) → Paso 24 (perfil y erosión) → Paso 25 (material, masa y $\zeta$) → Resumen

---

## Datos de entrada — De los documentos anteriores

**Pregunta:** ¿qué datos necesita el diseño de la tobera?

**Qué se obtiene:** la garganta, las propiedades del gas y el espacio disponible.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

| Símbolo | Nombre | Valor | Origen |
|---|---|---|---|
| $d_t$ | Diámetro de garganta | 26.7 mm | Modelo de cámara, paso 14 |
| $P_c$ | Presión de cámara de diseño | 2.5 MPa | Modelo de cámara, paso 14 |
| $\gamma$ | Relación de calores específicos | 1.135 | Modelo de cámara, paso 13 |
| $c^*$ | Velocidad característica | 893 m/s | Modelo de cámara, paso 13 |
| $T_c$ | Temperatura de la cámara | 1634 K | Modelo de cámara, paso 13 |
| $C_F$ | Coeficiente de empuje usado en la misión | 1.142 | Modelo de cámara, paso 13 |
| $D_i$ | Interior del tubo | 73.72 mm (acero), 69.84 mm (aluminio) | Carcasa, paso 18 |
| — | Masa de tobera estimada en la carcasa | 0.69 kg (acero), 0.62 kg (aluminio) | Carcasa, paso 20 |

</td>
<td valign="top">

#### SD.1 · Una tobera para los tres ejemplos

**Qué se supone.** Se diseña con $d_t$ = 26.7 mm. El Finocyl necesita 26.5 mm.

**Por qué se acepta.** La diferencia es de 0.2 mm. La tobera se fabrica con la garganta de cada grano; el resto del perfil es igual.

</td>
</tr>
</table>

> **Resultado:** garganta de 26.7 mm, gas a 2.5 MPa y 1634 K, y un tubo de 69.84 a 73.72 mm de interior.
>
> **Con este resultado →** el paso 22 elige cuánto se expande el gas.

---

## Paso 22 — Relación de expansión

**Pregunta:** ¿qué tan grande debe ser la salida de la tobera?

**Viene de:** $P_c$, $\gamma$ y $d_t$ (datos de entrada).

**Qué se obtiene:** la relación de áreas óptima y la elegida, con el diámetro de salida.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Qué hace la tobera

El gas sale de la cámara lento y caliente. En la **convergente** se acelera hasta la velocidad del sonido, que alcanza justo en la **garganta**. En la **divergente** se sigue acelerando, ya a velocidad supersónica, mientras se enfría y pierde presión.

#### 2. Variables

| Símbolo | Nombre |
|---|---|
| $\varepsilon = A_e/A_t$ | Relación de expansión: área de salida / área de garganta |
| $p_e$ | Presión del gas a la salida |
| $p_a$ | Presión del aire: 101.3 kPa al nivel del mar, 89.9 kPa a 1000 m |
| $M_e$ | Número de Mach a la salida |

#### 3. Expansión óptima

El empuje es máximo cuando el gas sale a la presión del aire, $p_e = p_a$. Para eso, el Mach de salida debe ser:

$$M_e = \sqrt{\frac{2}{\gamma - 1}\left[\left(\frac{p_c}{p_e}\right)^{\frac{\gamma-1}{\gamma}} - 1\right]}$$

y la relación de áreas:

$$\varepsilon = \frac{1}{M_e}\left[\frac{2}{\gamma+1}\left(1 + \frac{\gamma-1}{2}M_e^2\right)\right]^{\frac{\gamma+1}{2(\gamma-1)}}$$

| Altura | $p_a$ | $M_e$ | $\varepsilon$ óptima |
|---|---|---|---|
| Nivel del mar | 101.3 kPa | 2.62 | **4.64** |
| 1000 m | 89.9 kPa | 2.68 | 5.08 |

</td>
<td valign="top">

#### S22.1 · Expansión al nivel del mar

**Qué se supone.** La tobera se optimiza para el aire del nivel del mar.

**Por qué.** El motor quema en los primeros ~70 m de vuelo (misión común, paso 4). A 1000 m ya no hay empuje.

**Qué falta.** Confirmar la altura del sitio de lanzamiento de LASC. Si está alto, la presión del aire es menor y conviene una $\varepsilon$ algo mayor.

#### S22.2 · Flujo isentrópico con $\gamma$ constante

**Qué se supone.** Gas ideal sin fricción ni pérdida de calor, con $\gamma$ constante.

**Qué no incluye.** Las partículas de sales de potasio, que no se aceleran igual que el gas. Es una de las pérdidas que se revisan en el paso 23.

</td>
</tr>
<tr>
<td valign="top">

#### 4. Qué pasa con otras relaciones de área

| $\varepsilon$ | $C_F$ ideal (0 m) | $p_e$ | $d_e$ | Largo de divergente a 15° |
|---|---|---|---|---|
| 2 | 1.389 | 329 kPa | 37.8 mm | 21 mm |
| 3 | 1.445 | 183 kPa | 46.2 mm | 37 mm |
| **4** | **1.465** | **124 kPa** | **53.4 mm** | **50 mm** |
| 4.64 | 1.468 | 101 kPa | 57.5 mm | 57 mm |
| 6 | 1.459 | 72 kPa | 65.4 mm | 72 mm |
| 8 | 1.426 | 50 kPa | 75.5 mm | 91 mm |

El coeficiente de empuje $C_F$ se define en el paso 23.

#### 5. Elección: $\varepsilon$ = 4.0

$$d_e = d_t\sqrt{\varepsilon} = 26.7\sqrt{4.0} = 53.4\ \text{mm}$$

</td>
<td valign="top">

#### S22.3 · Por qué 4.0 y no la óptima

- **El empuje casi no cambia:** $C_F$ baja solo 0.2 % (de 1.468 a 1.465).
- **La tobera es 7 mm más corta** y más liviana.
- **Sale con un poco de presión de más** (124 kPa). Es más seguro que quedarse corto: con demasiada expansión, el chorro puede separarse de la pared.

**Por qué estos valores en la tabla:** de 2 a 8, para mostrar que el óptimo es plano y que la pérdida crece rápido con toberas demasiado grandes.

</td>
</tr>
</table>

> **Resultado del paso 22:** $\varepsilon$ = **4.0**, salida de **53.4 mm** de diámetro, con una pérdida de 0.2 % frente a la óptima.
>
> **Con este resultado →** el paso 23 calcula el coeficiente de empuje y lo compara con el usado en la misión.

---

## Paso 23 — Coeficiente de empuje

**Pregunta:** ¿cuánto empuje puede dar esta tobera y qué tan conservador es el $I_{sp}$ de 104 s usado en la misión?

**Viene de:** $\varepsilon$ = 4.0 (paso 22), $c^*$ y $C_F$ de la misión (datos de entrada).

**Qué se obtiene:** el $C_F$ ideal, la pérdida por divergencia y la eficiencia que implica el $I_{sp}$ de la misión.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Coeficiente de empuje

Dice cuánto multiplica la tobera el empuje que daría la presión sola sobre la garganta:

$$F = C_F\,P_c\,A_t$$

$$C_F = \sqrt{\frac{2\gamma^2}{\gamma-1}\left(\frac{2}{\gamma+1}\right)^{\frac{\gamma+1}{\gamma-1}}\left[1 - \left(\frac{p_e}{p_c}\right)^{\frac{\gamma-1}{\gamma}}\right]} + \left(\frac{p_e - p_a}{p_c}\right)\varepsilon$$

- El primer término es el empuje por la **velocidad** del gas.
- El segundo es el empuje por la **presión** sobrante en la salida.

Con $\varepsilon$ = 4.0 al nivel del mar: $C_F$ = **1.465**.

#### 2. Pérdida por divergencia

El gas sale en forma de cono, no recto hacia atrás. Solo cuenta la parte del empuje alineada con el eje:

$$\lambda = \frac{1 + \cos\alpha}{2}$$

| Semiángulo $\alpha$ | $\lambda$ |
|---|---|
| 12° | 0.989 |
| **15°** | **0.983** |
| 18° | 0.976 |

$$C_F = 1.465 \times 0.983 = 1.440$$

#### 3. Comparación con la misión

| | $C_F$ | $I_{sp} = c^*C_F/g_0$ |
|---|---|---|
| Ideal | 1.465 | 133 s |
| Con divergencia de 15° | 1.440 | 131 s |
| **Usado en la misión** | **1.142** | **104 s** |
| Eficiencia implícita | 1.142/1.440 = **0.79** | |

</td>
<td valign="top">

#### S23.1 · Por qué la misión usa 79 %

El $I_{sp}$ de 104 s viene del modelo termoquímico previo, que ya incluía pérdidas. Las pérdidas reales de un motor KNSB son:

- **Partículas:** las sales de potasio no se aceleran tanto como el gas (flujo bifásico).
- **Combustión incompleta:** el $c^*$ real es menor que el teórico.
- **Fricción y calor** en la pared de la tobera.

Una eficiencia del 79 % es **conservadora**.

#### S23.2 · Qué pasa si la tobera rinde más

Si el $I_{sp}$ real fuera 120 s, harían falta **1.55 kg** de propelente en vez de 1.79 kg (misión común, paso 5). Es decir, el diseño actual tiene margen de impulso.

**Cómo se sabe.** Con la prueba estática: empuje y presión medidos dan el $C_F$ y el $c^*$ reales.

#### S23.3 · Sensibilidad a la presión

| $P_c$ | $C_F$ ideal |
|---|---|
| 2.0 MPa | 1.424 |
| 2.5 MPa | 1.465 |
| 3.0 MPa | 1.492 |

> Dentro de la meseta, $C_F$ cambia menos de 3 %.

</td>
</tr>
</table>

> **Resultado del paso 23:** $C_F$ = **1.440** con divergencia de 15°. El $I_{sp}$ de la misión (104 s) equivale a una eficiencia de **79 %**: es conservador.
>
> **Con este resultado →** el paso 24 dibuja el perfil de la tobera.

---

## Paso 24 — Perfil y erosión de la garganta

**Pregunta:** ¿qué forma y qué medidas tiene la tobera, y qué pasa si la garganta se desgasta?

**Viene de:** $d_t$, $d_e$ (paso 22), $\alpha$ = 15° (paso 23) y $D_i$ (datos de entrada).

**Qué se obtiene:** las medidas del perfil y el efecto de la erosión sobre la presión.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Perfil cónico

| Tramo | Medida | Tubo de acero | Tubo de aluminio |
|---|---|---|---|
| Tapón (entra en el tubo) | Largo | 25 mm | 25 mm |
| Entrada de la convergente | Diámetro ($D_i$ − 6 mm) | 67.7 mm | 63.8 mm |
| Convergente a 45° | Largo | 20.5 mm | 18.6 mm |
| Garganta | Diámetro / tramo recto | 26.7 mm / 2 mm | 26.7 mm / 2 mm |
| Divergente a 15° | Largo | 49.8 mm | 49.8 mm |
| Salida | Diámetro | 53.4 mm | 53.4 mm |
| **Largo total** | | **~77 mm** | **~77 mm** |

Largo de la divergente:

$$L_{div} = \frac{(d_e - d_t)/2}{\tan 15°} = \frac{(53.4 - 26.7)/2}{0.268} = 49.8\ \text{mm}$$

El escalón de 3 mm en la entrada sirve de apoyo para el liner y el grano.

#### 2. Temperaturas del gas

| Lugar | Cálculo | Temperatura |
|---|---|---|
| Cámara | — | 1634 K |
| Garganta | $T_c \cdot 2/(\gamma+1)$ | 1531 K |
| Salida | $T_c\,(p_e/p_c)^{(\gamma-1)/\gamma}$ | 1143 K |

La garganta es donde el gas está más caliente **y** va más rápido: es el punto de mayor desgaste.

</td>
<td valign="top">

#### S24.1 · Perfil cónico en vez de campana

**Qué se supone.** Una divergente cónica de 15°.

**Por qué.** Es fácil de tornear y pierde solo 1.7 %. Una tobera de campana ganaría ~1 % pero necesita control numérico.

#### S24.2 · Convergente a 45°

**Por qué.** Es corta y cabe dentro del tapón de 25 mm. La convergente casi no afecta el empuje; solo debe guiar el gas sin escalones bruscos.

#### S24.3 · Redondeo de la garganta

**Qué se recomienda.** Redondear la unión de la convergente con la garganta, con un radio cercano al radio de garganta (~13 mm), y dejar un tramo recto corto de 2 mm.

**Por qué.** Evita que el flujo se despegue en la esquina y reduce la erosión.

> Es una práctica habitual, por confirmar al fabricar.

</td>
</tr>
<tr>
<td valign="top">

#### 3. Erosión de la garganta

Si la garganta se agranda, el gas sale más fácil y la presión baja. Con la fórmula del modelo de cámara (paso 14), $P \propto A_t^{-1/(1-n)}$:

| Aumento del diámetro de garganta | Presión |
|---|---|
| 0 | 2.50 MPa |
| +0.25 mm | 2.45 MPa |
| +0.50 mm | 2.41 MPa |
| +1.00 mm | 2.32 MPa |

</td>
<td valign="top">

#### S24.4 · La erosión no es crítica

Incluso con 1 mm de desgaste la presión sigue en la meseta (por encima de 1.5 MPa), y baja solo 7 %. El impulso casi no cambia, porque la masa de propelente es la misma.

**Qué sí importa.** Para una tobera **reutilizable**, medir la garganta después de cada prueba.

</td>
</tr>
</table>

> **Resultado del paso 24:** tobera cónica de **~77 mm** de largo: convergente a 45°, garganta de 26.7 mm, divergente a 15° y salida de 53.4 mm. Una erosión de 1 mm baja la presión solo a 2.32 MPa.
>
> **Con este resultado →** el paso 25 elige el material y calcula la masa.

---

## Paso 25 — Material, masa y fracción de propelente

**Pregunta:** ¿de qué se hace la tobera, cuánto pesa y cómo cambia la fracción de propelente?

**Viene de:** el perfil (paso 24) y la masa de la estructura sin tobera (carcasa, paso 21).

**Qué se obtiene:** dos opciones de material, sus masas y la $\zeta$ actualizada de cada ejemplo.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Dos opciones

| | Opción A | Opción B |
|---|---|---|
| Material | Acero al carbono (p. ej. 1020 o 1045), una sola pieza | Cuerpo de aluminio 6061-T6 con inserto de grafito |
| Dónde va el grafito | — | Final de la convergente, garganta y toda la divergente |
| Espesor de pared | 4 mm en la divergente | Grafito: 8 mm en la garganta, 5 mm en la divergente; camisa de Al de 3 mm |
| Fabricación | Torno, una pieza | Torno, dos piezas y ajuste |

#### 2. Masas (tubo de acero / tubo de aluminio)

| | Opción A: acero | Opción B: grafito + aluminio |
|---|---|---|
| Masa de la tobera | 0.64 / 0.57 kg | **0.28 / 0.26 kg** |
| Del cual, grafito | — | 0.07 kg |

Se calculan como piezas de revolución: cada tramo es un cono truncado, $V = \frac{\pi L}{3}(R_1^2 + R_1R_2 + R_2^2)$, y se resta el hueco por donde pasa el gas.

#### 3. Fuerza sobre la tobera

La presión empuja la tobera hacia afuera con $P_{MEOP}(A_i - A_t)$:

| | Tubo de acero | Tubo de aluminio |
|---|---|---|
| Fuerza | 11.1 kN | 9.8 kN |
| Con la que se calcularon los pernos | 12.8 kN | 11.5 kN |

Los pernos de la carcasa (paso 19) se calcularon con la tapa completa, así que **alcanzan** para la tobera.

</td>
<td valign="top">

#### S25.1 · Opción A: acero

**A favor.** Una sola pieza, barata, resistente al choque térmico. Es la práctica habitual en motores amateur de KNSB, cuya llama es relativamente fría (1634 K).

**En contra.** Es la más pesada.

#### S25.2 · Opción B: grafito y aluminio

**A favor.** Pesa menos de la mitad. El grafito resiste muy bien la temperatura y casi no se erosiona en combustiones cortas.

**En contra.**

- El grafito es frágil: hay que sostenerlo bien y protegerlo de golpes.
- El aluminio de la convergente, antes del grafito, queda expuesto al gas de la cámara. Necesita una capa protectora (por ejemplo, resina con carga cerámica), **por verificar en la prueba estática**.
- Hay que conseguir grafito de grado adecuado.

#### S25.3 · Densidades

Acero 7850, aluminio 2700 y grafito 1800 kg/m³ (valores típicos).

</td>
</tr>
<tr>
<td valign="top">

#### 4. Fracción de propelente actualizada

Se reemplaza la tobera estimada en la carcasa (paso 20) por la de este paso:

| | Tobera | Ej. 1: BATES + acero | Ej. 3: Finocyl + acero | Ej. 2: BATES + aluminio |
|---|---|---|---|---|
| Estructura | A | 3.11 kg | 2.81 kg | 2.38 kg |
| | **B** | **2.76 kg** | **2.46 kg** | **2.07 kg** |
| $\zeta$ | A | 0.366 | 0.389 | 0.429 |
| | **B** | **0.394** | **0.422** | **0.464** |
| Margen | A | +0.15 kg | +0.45 kg | +0.88 kg |
| | **B** | **+0.50 kg** | **+0.80 kg** | **+1.19 kg** |

Con la carcasa (paso 21) el margen era +0.10, +0.40 y +0.82 kg.

</td>
<td valign="top">

#### S25.4 · Qué se gana

- **Con acero (opción A):** la tobera es algo más corta que la estimada en la carcasa ($\varepsilon$ 4.0 en vez de 4.64) y gana ~50 g.
- **Con grafito (opción B):** se ganan **~0.35 kg** en cualquier ejemplo.

> Para el acero, el margen del ejemplo 1 pasa de 100 g a **500 g**: es la diferencia entre un diseño justo y uno con holgura.

</td>
</tr>
</table>

> **Resultado del paso 25:** tobera de **acero de ~0.64 kg** o de **grafito con aluminio de ~0.28 kg**. Con la opción B, la $\zeta$ real es **0.39, 0.42 y 0.46** y los márgenes, **+0.50, +0.80 y +1.19 kg**.
>
> **Con este resultado →** queda el resumen y lo que falta para fabricar.

---

## Resumen de la tobera

| Magnitud | Valor |
|---|---|
| Garganta | 26.7 mm (26.5 mm para el Finocyl) |
| Relación de expansión | 4.0 |
| Salida | 53.4 mm |
| Convergente / divergente | 45° / 15°, cónicas |
| Largo total | ~77 mm, con un tapón de 25 mm |
| $C_F$ ideal con divergencia | 1.440 (misión: 1.142, eficiencia 79 %) |
| Presión con 1 mm de erosión | 2.32 MPa, dentro de la meseta |
| Masa | 0.64 kg en acero; 0.28 kg en grafito + aluminio |

**Fracción de propelente y margen de masa, con la tobera B:**

| | Ej. 1: BATES + acero | Ej. 2: BATES + aluminio | Ej. 3: Finocyl + acero |
|---|---|---|---|
| $\zeta$ supuesta en el ejemplo | 0.40 | 0.55 | 0.40 |
| $\zeta$ con carcasa y tobera B | 0.39 | 0.46 | 0.42 |
| Margen | +0.50 kg | +1.19 kg | +0.80 kg |

**Qué se concluye**

- **El diseño de la tobera tiene poco riesgo:** el empuje es poco sensible a $\varepsilon$, a la presión y a la erosión.
- **El $I_{sp}$ de la misión es conservador:** la tobera podría rendir hasta ~131 s, frente a los 104 s supuestos.
- **El inserto de grafito vale la pena,** sobre todo para la carcasa de acero.

**Pendiente:**

1. **Prueba estática:** medir empuje y presión para obtener el $C_F$ y el $c^*$ reales.
2. **Altura del sitio de lanzamiento de LASC,** para ajustar $\varepsilon$.
3. **Grafito:** conseguir un proveedor y definir el ajuste del inserto en el cuerpo de aluminio.
4. **Protección de la convergente de aluminio** en la opción B.
