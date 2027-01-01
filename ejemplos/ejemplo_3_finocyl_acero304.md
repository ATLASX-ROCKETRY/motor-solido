# Ejemplo 3 — Grano Finocyl y carcasa de acero AISI 304

Este ejemplo toma los resultados de la misión común y diseña un motor con grano **Finocyl** (núcleo cilíndrico con aletas) y carcasa de acero inoxidable AISI 304, para el fuselaje de 100 mm. Usa el mismo diámetro de grano y el mismo material que el [ejemplo 1](ejemplo_1_bates_acero304.md), para comparar solo la forma del grano. Las ecuaciones del Finocyl están en [`docs/03_geometria_finocyl.md`](../docs/03_geometria_finocyl.md).

Cálculo: `python3 scripts/ejemplo3_finocyl.py` (tarda unos 30 s). El área de quemado del Finocyl no tiene fórmula cerrada: se obtiene con un **cálculo geométrico numérico** (campo de distancias, en `scripts/finocyl_geom.py`). No es una simulación del motor.

**Versión web:** https://atlasx-rocketry.github.io/motor-solido/ejemplos/ejemplo_3.html

## Cómo leer este documento

Cada paso es una hoja dividida en dos columnas:

- **Resolución** (izquierda): qué se calcula, con qué ecuación, qué significa cada término y el resultado.
- **Suposición y análisis** (derecha): qué se supone en esa fila, por qué se acepta y cuánto cambia el resultado si no se cumple. Solo usa lo calculado hasta ese paso.

Al final de cada paso se indica el **resultado** y qué permite calcular en el **paso siguiente**.

**Secuencia:** Datos de entrada → Paso 6 (presupuesto con acero) → Paso F1 (forma del Finocyl) → Paso F2 (cómo quema) → Paso F3 (búsqueda de la geometría) → Paso 12 (tubo del motor) → Comparación con el ejemplo 1

---

## Datos de entrada — De la misión común y del material

**Pregunta:** ¿con qué datos empieza este ejemplo y qué se mantiene igual al ejemplo 1?

**Qué se obtiene:** los valores heredados y las decisiones que hacen comparables los dos ejemplos.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### Valores que llegan de la misión común

| Símbolo | Nombre | Valor | Paso de origen |
|---|---|---|---|
| $m_0$ | Masa máxima al despegue, con motor y carga útil | 10 kg | 1 |
| $D_{cohete}$ | Diámetro exterior del fuselaje | 100 mm | 1 |
| $\bar F$ | Empuje medio del motor | 1600 N | 3 |
| $t_{b,dis}$ | Tiempo de combustión de diseño | 1.14 s | 5 |
| $m_p$ | Masa de propelente | 1.792 kg | 5 |
| $m_{resto}$ | Masa asignada al resto del cohete, con la carga útil | 4.95 kg | 6 |
| $\zeta_{min}$ | Fracción de propelente mínima | 0.355 | 6 |
| $V_p$ | Volumen de propelente | 1025 cm³ | 7 |
| $r$ | Velocidad de regresión en la meseta, a 2.5 MPa | 7.76 mm/s | Propelente |

#### Lo que se mantiene igual al ejemplo 1

| Decisión | Valor | Por qué |
|---|---|---|
| Material de la carcasa | Acero AISI 304 | Para comparar solo la forma del grano |
| Diámetro del grano | $D$ = 67.35 mm | El mismo tubo de 69.9 mm de diámetro interior |
| Fracción de propelente | $\zeta$ = 0.40 | El mismo supuesto de masa |

</td>
<td valign="top">

#### SD.1 · Una comparación justa

**Qué se supone.** Que basta con fijar el material, el diámetro y $\zeta$ para que la única diferencia entre los dos ejemplos sea la forma del grano.

**Por qué se acepta.** Así cualquier diferencia en largo, neutralidad o flujo másico se debe al grano.

**Qué no se compara aquí.** La presión de cámara y la tobera, que dependen del área de quemado y se calculan en el modelo de cámara.

</td>
</tr>
</table>

> **Resultado:** misma misión, mismo material y mismo diámetro que el ejemplo 1.
>
> **Con este resultado →** el paso 6 revisa el presupuesto de masa, que sale igual que en el ejemplo 1.

---

## Paso 6 — Presupuesto de masa con carcasa de acero

**Pregunta:** ¿cabe el cohete en 10 kg con una carcasa de acero?

**Viene de:** $m_p$ = 1.792 kg, $m_{resto}$ = 4.95 kg y $\zeta$ = 0.40 (misión común y datos de entrada).

**Qué se obtiene:** el margen de masa con los mismos supuestos del ejemplo 1.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. El mismo cálculo del ejemplo 1

Con los mismos datos, las cuentas del paso 6 del [ejemplo 1](ejemplo_1_bates_acero304.md) dan lo mismo:

| Magnitud | Cálculo | Valor |
|---|---|---|
| Motor completo | $m_p/\zeta$ = 1.792 / 0.40 | 4.48 kg |
| Estructura del motor | 4.48 − 1.792 | 2.69 kg |
| Total del cohete | 1.792 + 2.69 + 4.95 | 9.43 kg |
| **Margen** | 10 − 9.43 | **+0.57 kg** |
| Estructura máxima | 10 − 4.95 − 1.792 | 3.26 kg |

</td>
<td valign="top">

#### S6.1 · $\zeta$ = 0.40, como en el ejemplo 1

**Qué se supone.** La misma fracción de propelente del ejemplo 1, para comparar con los mismos supuestos.

**Qué falta.** La masa de la carcasa depende del largo del tubo, que todavía no se conoce: sale del diseño del grano.

</td>
</tr>
</table>

> **Resultado del paso 6:** con $\zeta$ = 0.40 el presupuesto **cierra** (+0.57 kg), igual que en el ejemplo 1.
>
> **Con este resultado →** el paso F1 define la forma del grano Finocyl. La $\zeta$ supuesta se verifica en las etapas de carcasa y tobera (resumen al final).

---

## Paso F1 — Forma del Finocyl

**Pregunta:** ¿qué es un grano Finocyl y con qué medidas se describe?

**Viene de:** las ecuaciones F1 a F3 de [`docs/03_geometria_finocyl.md`](../docs/03_geometria_finocyl.md).

**Qué se obtiene:** las variables del grano y las fórmulas de sus áreas y su largo.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Qué es un Finocyl

Es **un solo grano largo** con un hueco central de forma especial: un cilindro con **aletas** (ranuras) que salen hacia afuera. El nombre viene del inglés *fin* (aleta) y *cylinder* (cilindro).

A diferencia del BATES, no se corta en segmentos, y sus extremos se cubren (se inhiben) para que no quemen.

#### 2. Variables

| Símbolo | Nombre | Unidad |
|---|---|---|
| $D$ | Diámetro exterior del grano | mm |
| $r_c$ | Radio del núcleo cilíndrico | mm |
| $n_f$ | Número de aletas | — |
| $w_f$ | Ancho de cada aleta | mm |
| $R_f$ | Radio hasta la punta de la aleta | mm |
| $R_f - r_c$ | Largo de cada aleta | mm |
| $L$ | Largo del grano | mm |
| $A_{port,0}$ | Área inicial del hueco (puerto) | mm² |
| $A_{prop}$ | Área de propelente en la sección | mm² |

#### 3. Áreas y largo

Área inicial del hueco, como el círculo más las aletas:

$$A_{port,0} \approx \pi r_c^2 + n_f\,w_f\,(R_f - r_c)$$

Área de propelente en la sección, y largo necesario para el volumen de la misión:

$$A_{prop} = \frac{\pi}{4}D^2 - A_{port,0} \qquad\qquad L = \frac{V_p}{A_{prop}}$$

</td>
<td valign="top">

#### SF1.1 · Extremos inhibidos

**Qué se supone.** Las dos caras planas del grano están cubiertas y no queman.

**Por qué se acepta.** Es lo habitual en un Finocyl. Así toda la superficie que quema está en el hueco y el área de quemado es perímetro × largo.

#### SF1.2 · Aletas rectangulares

**Qué se supone.** Las aletas son rectángulos de ancho constante.

**Por qué se acepta.** Es la forma más simple de fabricar con un macho (mandril) de colado.

**Qué se aproxima.** La fórmula de $A_{port,0}$ ignora el pequeño solape entre las aletas y el círculo. El cálculo numérico es exacto.

</td>
</tr>
</table>

> **Resultado del paso F1:** el grano se describe con $D$, $r_c$, $n_f$, $w_f$ y $R_f$; el largo sale de $L = V_p/A_{prop}$.
>
> **Con este resultado →** el paso F2 explica cómo cambia el área que quema.

---

## Paso F2 — Cómo quema un Finocyl

**Pregunta:** ¿cómo se calcula el área de quemado si la forma del hueco cambia mientras quema?

**Viene de:** las ecuaciones F4 a F6 de [`docs/03_geometria_finocyl.md`](../docs/03_geometria_finocyl.md).

**Qué se obtiene:** el método para obtener $A_b(x)$ y por qué se hace con computador.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Regresión en dirección normal

Cada punto de la superficie retrocede **hacia dentro del propelente**, perpendicular a la superficie, a la misma velocidad $r$. Después de quemar un espesor $x$, el hueco es el conjunto de todos los puntos que están a distancia $x$ o menos del hueco inicial (principio de Huygens).

Por eso las esquinas de las aletas **se redondean** al quemar y los espacios entre aletas se van llenando: la forma cambia y no hay una fórmula cerrada para el área.

#### 2. Cómo se calcula

1. Se divide la sección en una malla de puntos muy fina (0.05 mm).
2. Para cada punto se calcula su distancia al hueco inicial.
3. El área del hueco cuando se ha quemado $x$ es el área de los puntos con distancia ≤ $x$.
4. El perímetro que quema es cuánto crece esa área por cada mm quemado: $\mathcal{P}(x) = dA/dx$.
5. Con los extremos inhibidos, el área de quemado es:

$$A_b(x) = \mathcal{P}(x)\cdot L$$

#### 3. Cuándo se acaba

- **En la punta de la aleta** la llama llega primero a la pared, cuando $x = D/2 - R_f$.
- **Entre las aletas** queda un poco de propelente (*sliver*) que se quema después, con área decreciente. Es la **cola** de la curva de empuje.

</td>
<td valign="top">

#### SF2.1 · Es un cálculo geométrico, no una simulación

**Qué se hace.** Solo geometría: distancias en una malla. No se resuelven ecuaciones de gas ni de vuelo.

**Por qué con computador.** La forma del hueco cambia de manera complicada y habría que calcular miles de distancias.

**Qué tan fino es.** Con una malla de 0.05 mm, el error en el área es mucho menor que el efecto de las tolerancias de fabricación.

#### SF2.2 · Regresión uniforme

**Qué se supone.** Toda la superficie retrocede a la misma velocidad, como en el BATES (S8.1 del ejemplo 1).

**Cuándo falla.** Si el gas va muy rápido por el hueco (combustión erosiva). Se revisa con el flujo másico $G$ en el paso F3.

</td>
</tr>
</table>

> **Resultado del paso F2:** $A_b(x) = \mathcal{P}(x)\cdot L$, calculado con el campo de distancias.
>
> **Con este resultado →** el paso F3 busca las medidas de aletas y núcleo que dan el empuje más parejo.

---

## Paso F3 — Búsqueda de la geometría

**Pregunta:** ¿qué número de aletas, ancho, núcleo y largo de aleta dan un área de quemado pareja, cumplen el tiempo de combustión y no aceleran demasiado el gas?

**Viene de:** $D$ = 67.35 mm, $V_p$ = 1025 cm³, $t_{b,dis}$ = 1.14 s y $r$ = 7.76 mm/s (datos de entrada), y el método del paso F2.

**Qué se obtiene:** las medidas del grano Finocyl y su curva de área de quemado.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Qué se prueba

Se calculan todas las combinaciones de:

| Variable | Valores probados |
|---|---|
| Número de aletas $n_f$ | 4, 6, 8, 10 y 12 |
| Ancho de aleta $w_f$ | 3, 4, 5 y 6 mm |
| Radio del núcleo $r_c$ | 10 a 26 mm, cada 1 mm |
| Radio de la punta $R_f$ | desde $r_c$ + 2 mm hasta 3 mm de la pared, cada 1 mm |

#### 2. Qué se exige

| Criterio | Condición | Por qué |
|---|---|---|
| Tiempo de combustión | 95 % del propelente quemado en 1.14 s ± 5 % | Es el tiempo de la misión para dar 1600 N |
| Flujo másico | $G \le$ 1400 kg/m²s | Evitar combustión erosiva |
| Objetivo | Mínima variación de $A_b$ entre 0 y 90 % de masa quemada | Empuje lo más parejo posible |

Cumplen los dos criterios **161 combinaciones**. Las más parejas son:

| Variación | $n_f$ | $w_f$ | $r_c$ | $R_f$ | Largo $L$ | $t_{95}$ | $G$ | Carga volumétrica |
|---|---|---|---|---|---|---|---|---|
| **2.7 %** | **12** | **4 mm** | **22 mm** | **25 mm** | **540 mm** | **1.13 s** | **943** | **53 %** |
| 2.9 % | 10 | 5 mm | 21 mm | 25 mm | 519 mm | 1.13 s | 980 | 55 % |
| 4.1 % | 10 | 4 mm | 21 mm | 25 mm | 508 mm | 1.19 s | 990 | 57 % |
| 4.6 % | 12 | 5 mm | 22 mm | 25 mm | 551 mm | 1.13 s | 936 | 52 % |
| 5.2 % | 12 | 3 mm | 22 mm | 25 mm | 530 mm | 1.13 s | 958 | 54 % |

$G$ en kg/m²s. La búsqueda usa una malla de 0.2 mm para ir rápido; el diseño elegido se recalcula después con 0.05 mm (fila 3), por eso algunas cifras cambian en el último decimal (943 → 944 kg/m²s, 1.13 → 1.11 s).

</td>
<td valign="top">

#### SF3.1 · Por qué el 95 % y no el 100 %

**Qué se supone.** Que el tiempo de combustión útil es el que tarda en quemarse el 95 % del propelente.

**Por qué se acepta.** El último 5 % se quema entre las aletas, con área cada vez menor (la cola). Aporta poco empuje y no sirve para salir del riel.

**Qué tolerancia.** Se admite ±5 % sobre 1.14 s. Con la regresión de la meseta, eso es ±0.4 mm de espesor.

#### SF3.2 · Qué muestra la tabla

- **Las mejores opciones tienen aletas muy cortas** (3 a 4 mm) y muchas (10 a 12). Es casi un tubo con ranuras.
- **Todas tienen el núcleo grande** (21 a 22 mm de radio): hace falta un hueco amplio para que el gas no acelere demasiado.
- **El ancho de aleta importa:** pasar de 4 a 3 mm con 12 aletas sube la variación de 2.7 a 5.2 %.

</td>
</tr>
<tr>
<td valign="top">

#### 3. Diseño elegido

| Medida | Símbolo | Valor |
|---|---|---|
| Diámetro del grano | $D$ | 67.35 mm |
| Radio del núcleo | $r_c$ | **22 mm** (diámetro de 44 mm) |
| Número de aletas | $n_f$ | **12** |
| Ancho de cada aleta | $w_f$ | **4 mm** |
| Radio hasta la punta | $R_f$ | **25 mm** (aletas de 3 mm de largo) |
| Largo del grano | $L$ | **540 mm** |
| Alma en la punta de la aleta | $D/2 - R_f$ | 8.68 mm |

**Comprobación de las áreas, a mano:**

$$A_{port,0} \approx \pi (22)^2 + 12 \times 4 \times 3 = 1521 + 144 = 1665\ \text{mm}^2$$

$$A_{prop} = \frac{\pi}{4}(67.35)^2 - 1666 = 3563 - 1666 = 1897\ \text{mm}^2$$

$$L = \frac{V_p}{A_{prop}} = \frac{1\,024\,700}{1897} \approx 540\ \text{mm}$$

La carga volumétrica es $1897 / 3563$ = **53 %**.

</td>
<td valign="top">

#### SF3.3 · El alma en la punta de la aleta

El alma en la punta (8.68 mm) es casi la misma que el alma del BATES (8.86 mm). No es casualidad: los dos granos tienen que quemarse en el mismo tiempo, con la misma velocidad de regresión.

#### SF3.4 · Fabricación

**Qué exige.** Un macho de colado con 12 aletas de 4 mm × 3 mm, que se pueda sacar sin romper el grano.

**Riesgo.** Una tolerancia de ±0.5 mm en las aletas cambia la neutralidad de forma apreciable (ver SF3.2).

</td>
</tr>
<tr>
<td valign="top">

#### 4. Curva del área de quemado

| Masa quemada | Espesor $x$ | $A_b$ |
|---|---|---|
| 0 % | 0.1 mm | 113 916 mm² |
| 20 % | 1.8 mm | 113 200 mm² |
| 40 % | 3.7 mm | 113 552 mm² |
| 60 % | 5.5 mm | 113 768 mm² |
| 70 % | 6.4 mm | 112 944 mm² |
| 90 % | 8.2 mm | **115 902 mm²** (máxima) |
| 95 % | 8.6 mm | 99 787 mm² |
| 98 % | 9.1 mm | 37 378 mm² |

**Qué muestra:**

- Entre 0 y 90 % de masa el área varía **2.7 %**: el grano es casi neutro.
- A partir del 95 %, la llama llega a la pared en la punta de las aletas y el área cae rápido: es la cola.
- El 95 % se quema en 1.11 s; el último propelente, a los 1.30 s.

#### 5. Verificaciones

| Qué se comprueba | Cálculo | Resultado |
|---|---|---|
| Flujo másico | $\rho_p\,r\,A_{b,max}/A_{port,0} = 1749 \times 0.00776 \times 0.1159 / 0.001666$ | 944 kg/m²s ✓ |
| Gasto medio | $\rho_p\,r\,\bar A_b = 1749 \times 0.00776 \times 0.1138$ | 1.544 kg/s |
| Gasto de la misión | $m_p/t_b = 1.792/1.142$ | 1.569 kg/s |

</td>
<td valign="top">

#### SF3.5 · Por qué el gasto medio da un 1.6 % menos

En el BATES los dos caminos daban exactamente lo mismo. Aquí el gasto medio entre 0 y 90 % de masa (1.544 kg/s) queda un 1.6 % por debajo del de la misión (1.569 kg/s).

**Por qué.** En el Finocyl, el último 5 % del propelente se quema en la cola, más lento. Para entregar la misma masa en total, el tramo principal dura un poco más que en el BATES. La diferencia es pequeña y está dentro de la tolerancia del ±5 % sobre el tiempo.

> Empuje medio aproximado en el tramo principal: 1.544 × 1020 ≈ 1575 N, cerca de los 1600 N de la misión.

</td>
</tr>
</table>

> **Resultado del paso F3:** Finocyl de **12 aletas de 4 × 3 mm** sobre un núcleo de 44 mm, con **540 mm** de largo. Variación de área de 2.7 %, flujo másico de 944 kg/m²s y carga volumétrica de 53 %.
>
> **Con este resultado →** el paso 12 calcula el tubo del motor.

---

## Paso 12 — Dimensiones del tubo del motor

**Pregunta:** ¿qué diámetro interior y qué largo debe tener el tubo de la carcasa?

**Viene de:** $D$ = 67.35 mm y $L$ = 540 mm (paso F3).

**Qué se obtiene:** las medidas interiores del tubo.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Diámetro interior

Igual que en el ejemplo 1, porque el diámetro del grano es el mismo:

$$D_{int} = D + 2\,e_{liner} + 2\,\delta = 67.35 + 2(1.0) + 2(0.25) = 69.9\ \text{mm}$$

Con una pared de 3 mm por lado (supuesto), el tubo mide ~76 mm por fuera y cabe en el fuselaje de 100 mm.

#### 2. Largo del grano

Es un solo grano, sin separaciones entre segmentos:

$$L_{grano} = 540\ \text{mm}$$

A esto se suman las tapas y la tobera, que se diseñan en las etapas de carcasa y tobera.

#### 3. Efecto del largo en la masa

La carcasa es un tubo: su masa crece con el largo. El grano Finocyl mide **540 mm**, frente a los **637 mm** del BATES (ejemplo 1, paso 12). Si el tubo fuera ~60 % de la estructura del paso 6 (2.69 kg) y su masa creciera con el largo:

- Estructura: $2.69 - 1.61 + 1.61 \times 540/637 \approx 2.44$ kg
- $\zeta \approx 1.792/(1.792 + 2.44) \approx 0.42$
- Margen ≈ **+0.82 kg**, frente a +0.57 kg del paso 6

</td>
<td valign="top">

#### S12.1 · Liner y holgura

**Qué se supone.** Los mismos valores del ejemplo 1: liner de 1.0 mm y holgura de 0.25 mm.

**Por qué se acepta.** Se mantiene el mismo tubo para comparar solo el grano.

#### S12.2 · Un solo grano largo

Un grano de 540 mm de una sola pieza es más difícil de colar y de manipular que 5 segmentos de 126 mm. Se debe evaluar con el método de fabricación del equipo.

#### S12.3 · Estimación gruesa del efecto del largo

**Qué se supone.** Que el tubo es ~60 % de la estructura del motor y que su masa es proporcional al largo.

**Por qué sirve.** Da el sentido y el orden del efecto: el Finocyl, más corto, deja más margen de masa.

> El valor real sale de las etapas de carcasa y tobera.

</td>
</tr>
</table>

> **Resultado del paso 12:** tubo de **69.9 mm** de diámetro interior y **540 mm** de largo de grano, más tapas y tobera. Por el tubo más corto, el margen de masa sería de unos **+0.82 kg** (estimación).
>
> **Con este resultado →** termina la geometría. Lo que sigue es comparar con el ejemplo 1.

---

## Comparación con el ejemplo 1

Los dos ejemplos tienen la misma misión, el mismo acero y el mismo diámetro de grano. Solo cambia la forma del grano.

| Magnitud | Ejemplo 1: BATES | **Ejemplo 3: Finocyl** |
|---|---|---|
| Piezas de propelente | 5 segmentos | **1 grano** |
| Largo de propelente | 637 mm | **540 mm (−15 %)** |
| Carga volumétrica | 45 % | **53 %** |
| Variación del área (0–90 %) | **1.6 %** | 2.7 % |
| Cola de combustión | No (las caras terminan juntas) | Sí: el último 5 % |
| Flujo másico (preliminar) | **816 kg/m²s** | 944 kg/m²s |
| Margen de masa con $\zeta$ = 0.40 | +0.57 kg | +0.57 kg (≈ +0.8 kg por el tubo más corto) |
| Tubo: diámetro interior | 69.9 mm | 69.9 mm |
| Fabricación | Moldes simples, 5 piezas | Macho con 12 aletas, 1 pieza larga |

**Qué se concluye**

- **El Finocyl aprovecha mejor el espacio:** es un 15 % más corto, así que la carcasa de acero pesa menos.
- **El BATES es más parejo y más simple:** menos variación de área, sin cola, menos flujo másico y moldes más sencillos.
- **Cambió respecto de la versión de 150 mm:** allí el Finocyl resultaba un 25 % más largo que el BATES. Con 100 mm y una combustión más corta, el alma delgada hace que el BATES deje mucho hueco entre segmentos y en el núcleo, y el Finocyl gana en largo.

**Pendiente para la etapa de carcasa** (resuelto en el resumen de la verificación, más abajo):

1. **Modelo de cámara:** la cola del Finocyl cambia la curva de presión al final de la combustión.
2. **Espesor de pared y masa real:** confirmar el beneficio del tubo más corto.
3. **Fabricación:** prototipo del macho de 12 aletas y prueba de colado de un grano de 540 mm.

---

## Resumen de la verificación: cámara, carcasa y tobera

Este ejemplo supuso la fracción de propelente $\zeta$ en el paso 6, porque la estructura del motor todavía no estaba diseñada. Las etapas siguientes ([modelo de cámara](04_modelo_camara.md), [carcasa](05_carcasa.md) y [tobera](06_tobera.md)) ya calcularon esas piezas. Esta tabla compara lo supuesto con lo calculado.

| Magnitud | Supuesto en este ejemplo | Calculado | Dónde |
|---|---|---|---|
| Presión máxima | Meseta del KNSB (1.5 a 3.8 MPa), S10.1 | **2.55 MPa** (simulado) | Modelo de cámara, paso 15 |
| Garganta de la tobera | — | **26.5 mm** | Modelo de cámara, paso 14 |
| Tubo | ~76 mm por fuera, pared de 3 mm supuesta | **76.2 × 1.24 mm**, acero 304 | Carcasa, paso 18 |
| Liner | 1.0 mm | **2.94 mm** (el tubo delgado deja más espacio) | Carcasa, paso 18 |
| Pernos M5 por tapa | — | 15 | Carcasa, paso 19 |
| Largo del tubo | — | 600 mm (97 mm menos que el BATES) | Carcasa, paso 21 |
| Estructura del motor | 2.69 kg (≈ 2.44 kg por el tubo corto, S12.3) | 2.81 kg (tobera de acero) · **2.46 kg** (tobera de grafito) | Tobera, paso 25 |
| **$\zeta$** | **0.40** (≈ 0.42, S12.3) | 0.39 · **0.42** | Tobera, paso 25 |
| **Margen de masa** | **+0.57 kg** (≈ +0.82 kg, S12.3) | +0.45 kg · **+0.80 kg** | Tobera, paso 25 |

**Qué cambia**

- **El grano no cambia.** La presión sube al final de la combustión, como se esperaba por la forma de la curva de área (paso F3), pero no pasa de 2.55 MPa.
- **La estimación de S12.3 resultó acertada** con la tobera de grafito (+0.80 kg frente a +0.82 kg). Con tobera de acero el margen es menor, +0.45 kg.
- **El Finocyl sigue ganando en masa al BATES** con acero: 300 g más de margen, por el tubo más corto.

La cola del Finocyl alarga la combustión hasta 1.39 s (modelo de cámara, paso 15), pero el impulso total es el mismo: 1827 N·s.
