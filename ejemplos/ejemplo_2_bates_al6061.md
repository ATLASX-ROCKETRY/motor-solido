# Ejemplo 2 — Grano BATES y carcasa de aluminio 6061-T6

Este ejemplo toma los resultados de la misión común y diseña un motor con grano BATES y carcasa de aluminio 6061-T6, para el fuselaje de 100 mm. Es el mismo grano del [ejemplo 1](ejemplo_1_bates_acero304.md); lo que cambia es el material de la carcasa. Aplica las ecuaciones de [`docs/01_mision_a_geometria.md`](../docs/01_mision_a_geometria.md) y [`docs/02_numero_de_granos.md`](../docs/02_numero_de_granos.md).

Cálculo: `python3 scripts/ejemplo2_bates.py`. Todas las cuentas son fórmulas escritas en cada paso; el script solo las evalúa para que los números se puedan reproducir. **En este ejemplo no hay valores simulados**, salvo los que llegan de la misión común, que se indican.

**Versión web:** https://atlasx-rocketry.github.io/motor-solido/ejemplos/ejemplo_2.html

## Cómo leer este documento

Cada paso es una hoja dividida en dos columnas:

- **Resolución** (izquierda): qué se calcula, con qué ecuación, qué significa cada término y el resultado.
- **Suposición y análisis** (derecha): qué se supone en esa fila, por qué se acepta y cuánto cambia el resultado si no se cumple. Solo usa lo calculado hasta ese paso.

Al final de cada paso se indica el **resultado** y qué permite calcular en el **paso siguiente**.

**Secuencia:** Datos de entrada → Paso 6 (presupuesto con aluminio) → Pasos 8 a 11 (geometría del grano) → Paso 12 (tubo del motor) → Comparación con el ejemplo 1 → Animación interactiva

---

## Datos de entrada — De la misión común y del material

**Pregunta:** ¿con qué datos empieza este ejemplo y en qué se diferencia del ejemplo 1?

**Qué se obtiene:** los valores heredados de la misión común, las propiedades del aluminio y dónde entra el material en el cálculo.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### Valores que llegan de la misión común

Son los mismos del ejemplo 1, calculados en [`00_mision_comun.md`](00_mision_comun.md) para el fuselaje de 100 mm.

| Símbolo | Nombre | Valor | Paso de origen |
|---|---|---|---|
| $m_0$ | Masa máxima al despegue, con motor y carga útil | 10 kg | 1 |
| $D_{cohete}$ | Diámetro exterior del fuselaje | 100 mm | 1 |
| $\bar F$ | Empuje medio del motor | 1600 N | 3 |
| $I_{dis}$ | Impulso de diseño | 1828 N·s | 5 |
| $t_{b,dis}$ | Tiempo de combustión de diseño | 1.14 s | 5 |
| $m_p$ | Masa de propelente | 1.792 kg | 5 |
| $m_{resto}$ | Masa asignada al resto del cohete, con la carga útil | 4.95 kg | 6 |
| $\zeta_{min}$ | Fracción de propelente mínima | 0.355 | 6 |
| $V_p$ | Volumen de propelente | 1025 cm³ | 7 |

</td>
<td valign="top">

#### SD.1 · Los valores se heredan, no se recalculan

**Qué se supone.** Que los resultados de la misión común son correctos.

**Por qué se acepta.** Cada uno tiene sus propias suposiciones analizadas en ese documento.

**Qué pasa si cambia alguno.** Hay que rehacer este ejemplo y el ejemplo 1 desde el paso donde se use.

</td>
</tr>
<tr>
<td valign="top">

#### Material de la carcasa: aluminio 6061-T6

| Propiedad | Símbolo | Aluminio 6061-T6 | Acero 304 (ejemplo 1) |
|---|---|---|---|
| Límite elástico | $\sigma_y$ | ~276 MPa | ~205 MPa |
| Resistencia última | $\sigma_u$ | ~310 MPa | ~515 MPa |
| Densidad | $\rho$ | ~2700 kg/m³ | ~8000 kg/m³ |
| Resistencia específica | $\sigma_y/\rho$ | ~102 kN·m/kg | ~26 kN·m/kg |

**Qué significa la resistencia específica:** cuánta resistencia se obtiene por cada kilo de material. El aluminio tiene unas **4 veces más** que el acero 304. A igual presión, una carcasa de aluminio puede pesar bastante menos.

#### Dónde entra el material en este ejemplo

| Paso | ¿Depende del material? | Por qué |
|---|---|---|
| 6 · Presupuesto de masa | **Sí** | A través de la fracción de propelente $\zeta$ |
| 8 a 11 · Geometría del grano | No | Las ecuaciones solo tienen medidas del grano, $V_p$ y $t_b$ |
| 12 · Tubo del motor | **En parte** | El aluminio puede necesitar un liner más grueso |

</td>
<td valign="top">

#### SD.2 · Propiedades de catálogo

**Qué se supone.** Valores típicos de catálogo para aluminio 6061 en estado T6, a temperatura ambiente.

**Por qué se acepta.** Son suficientes para una primera estimación.

**Qué pasa si no se cumple.** Hay que usar el certificado del material que se compre.

#### SD.3 · El aluminio pierde resistencia con el calor

**Qué se sabe.** El 6061-T6 pierde resistencia de forma apreciable por encima de unos 150 °C. Los gases de la cámara están a más de 1500 K, así que la pared no puede llegar a calentarse.

**Qué implica.** El **liner** (tubo aislante entre el grano y la carcasa) es más importante que con acero. Su espesor se revisa en el paso 12.

> Dato de referencia general, por verificar con la ficha técnica del material y un análisis térmico.

</td>
</tr>
</table>

> **Resultado:** mismos valores de la misión común que el ejemplo 1; el material cambia el presupuesto de masa y, en parte, el tubo.
>
> **Con este resultado →** el paso 6 revisa el presupuesto de 10 kg con una carcasa de aluminio.

---

## Paso 6 — Presupuesto de masa con carcasa de aluminio

**Pregunta:** si la carcasa es de aluminio, ¿cuánto pesa el cohete completo y cuánta masa sobra?

**Viene de:** $m_p$ = 1.792 kg, $m_{resto}$ = 4.95 kg y $\zeta_{min}$ = 0.355 (misión común, pasos 5 y 6).

**Qué se obtiene:** el margen de masa con aluminio y la comparación con el acero.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### Variables

| Símbolo | Nombre | Unidad |
|---|---|---|
| $\zeta$ | Fracción de propelente: qué parte del motor completo es propelente | — |
| $m_{motor}$ | Masa del motor completo, cargado | kg |
| $m_{estr}$ | Masa de la estructura del motor: carcasa, tapas, tobera y liner | kg |
| $m_{resto,disp}$ | Masa que queda disponible para el resto del cohete | kg |

</td>
<td valign="top">

*Fila de definiciones: no hay suposiciones.*

</td>
</tr>
<tr>
<td valign="top">

#### 1. La idea: repartir 10 kg

Igual que en el ejemplo 1, los 10 kg se reparten en tres partes:

| Parte | Masa | Estado |
|---|---|---|
| Propelente | 1.792 kg | Conocido (misión común, paso 5) |
| Estructura del motor (aluminio) | **¿?** | Se estima en este paso |
| Resto del cohete, con la carga útil | 4.95 kg | Asignado por el equipo |
| **Total** | **≤ 10 kg** | Límite de la misión |

#### 2. Masa del motor completo

##### Ecuación

$$m_{motor} = \frac{m_p}{\zeta}$$

- $m_p$ = 1.792 kg: masa de propelente.
- $\zeta$ = 0.55: de cada 10 kg de motor, 5.5 kg son propelente y 4.5 kg son estructura (ver S6.1).

##### Cálculo

$$m_{motor} = \frac{1.792\ \text{kg}}{0.55} = 3.26\ \text{kg}$$

$$m_{estr} = m_{motor} - m_p = 3.26 - 1.792 = 1.47\ \text{kg}$$

> El motor completo pesa **3.26 kg**, de los cuales **1.47 kg** son estructura. Con acero eran 4.48 y 2.69 kg.

#### 3. ¿Cabe todo en 10 kg?

##### Manera A: sumar todas las partes

| Parte | Masa |
|---|---|
| Propelente | 1.792 kg |
| Estructura del motor (aluminio) | 1.47 kg |
| Resto del cohete | 4.95 kg |
| **Total del cohete** | **8.21 kg** |
| Límite | 10.00 kg |
| **Sobra** | **1.79 kg** |

##### Manera B: lo que queda para el resto del cohete

$$m_{resto,disp} = m_0 - m_{motor} = 10 - 3.26 = 6.74\ \text{kg}$$

$$\text{margen} = m_{resto,disp} - m_{resto} = 6.74 - 4.95 = +1.79\ \text{kg}$$

> **+1.79 kg significa que sobran 1.79 kg:** el cohete completo pesaría 8.21 kg.

</td>
<td valign="top">

#### S6.1 · $\zeta$ = 0.55 para un motor de aluminio

**Qué se supone.** Una fracción de propelente de 0.55.

**Por qué se acepta.** El espesor de la carcasa todavía no se conoce. Los motores amateur de aluminio suelen tener $\zeta$ entre 0.50 y 0.60, más alta que los de acero porque la carcasa pesa menos.

**Cuándo se verifica.** En la etapa de carcasa, cuando se calcule el espesor de pared con la presión máxima y la temperatura de la pared.

##### Sensibilidad

Se repite el cálculo con el rango típico del aluminio (0.50 a 0.60) y con 0.45, un aluminio con tapas y tobera pesadas.

| $\zeta$ | Masa del motor | Estructura | Margen |
|---|---|---|---|
| 0.45 | 3.98 kg | 2.19 kg | +1.07 kg |
| 0.50 | 3.58 kg | 1.79 kg | +1.47 kg |
| **0.55** | **3.26 kg** | **1.47 kg** | **+1.79 kg** |
| 0.60 | 2.99 kg | 1.19 kg | +2.06 kg |

> Incluso en el caso pesimista de 0.45, sobra más de 1 kg.

</td>
</tr>
<tr>
<td valign="top">

#### 4. Cuánto puede pesar la estructura como máximo

El límite es el mismo del ejemplo 1, porque no depende del material:

$$m_{estr,max} = m_0 - m_{resto} - m_p = 10 - 4.95 - 1.792 = 3.26\ \text{kg}$$

| | Aluminio ($\zeta$ = 0.55) | Acero ($\zeta$ = 0.40) | Máximo permitido |
|---|---|---|---|
| Estructura del motor | 1.47 kg | 2.69 kg | **3.26 kg** |
| Holgura | **1.79 kg** | 0.57 kg | — |

</td>
<td valign="top">

#### S6.2 · Para qué sirve la masa que sobra

Los 1.79 kg de margen se pueden usar de tres formas, y es una decisión del equipo:

1. **Carga útil mayor:** más sensores o instrumentos, sin pasar de 10 kg.
2. **Protección térmica:** un liner más grueso para el aluminio (paso 12) cuesta poca masa.
3. **Cohete más liviano:** con menos de 10 kg hace falta menos impulso. Habría que rehacer la misión común con la masa nueva.

> El margen solo es real si la carcasa logra $\zeta$ ≈ 0.55. Se confirma en la etapa de carcasa.

</td>
</tr>
</table>

> **Resultado del paso 6:** con $\zeta$ = 0.55 el presupuesto **cierra con holgura** (sobran 1.79 kg). La estructura debe pesar **3.26 kg o menos**; se estiman 1.47 kg.
>
> **Con este resultado →** el material ya dejó su huella en la masa. Los pasos 8 a 11 definen el grano, que es el mismo del ejemplo 1. La $\zeta$ supuesta se verifica en las etapas de carcasa y tobera (resumen al final).

---

## Pasos 8 a 11 — Geometría del grano

**Pregunta:** ¿cambia el grano si la carcasa es de aluminio?

**Viene de:** los pasos 8 a 11 del [ejemplo 1](ejemplo_1_bates_acero304.md), donde están todas las ecuaciones explicadas.

**Qué se obtiene:** las medidas del grano y por qué son las mismas del ejemplo 1.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Por qué la geometría es la misma

Las ecuaciones de los pasos 8 a 11 son:

| Paso | Ecuación | Qué necesita |
|---|---|---|
| 8 | $A_b(x)$, $V_{seg}$, $w = (D - d_0)/2$ | Medidas del grano |
| 9 | $L_0 = (3D + d_0)/2$ | Medidas del grano |
| 10 | $w = r\,t_{b,dis}$ | Propelente y tiempo de combustión |
| 11 | $D = 2w/(1 - k)$, $N = V_p/V_{seg}$ | Alma, núcleo y volumen de propelente |

Ninguna tiene una propiedad del material de la carcasa. Como $t_{b,dis}$, $V_p$ y el propelente son los mismos del ejemplo 1, **el grano sale igual**.

#### 2. Medidas del grano

| Medida | Símbolo | Valor |
|---|---|---|
| Alma | $w$ | 8.86 mm |
| Fracción de núcleo | $k$ | 0.737 |
| Diámetro del grano | $D$ | **67.4 mm** |
| Diámetro del núcleo | $d_0$ | **49.6 mm** |
| Largo de cada segmento | $L_0$ | **125.8 mm** |
| Número de segmentos | $N$ | **5** |
| Variación del área de quemado | — | 1.6 % |
| Flujo másico (preliminar) | $G$ | 816 kg/m²s |

</td>
<td valign="top">

#### S8-11 · Qué se hereda del ejemplo 1

**Qué se supone.** Todas las suposiciones de los pasos 8 a 11 del ejemplo 1: regresión uniforme, caras libres, presión en la meseta del KNSB y los criterios para elegir $N$ = 5.

**Por qué se acepta.** El material de la carcasa no cambia cómo quema el propelente.

**Qué podría cambiar.** Dos cosas, ninguna en esta etapa:

- **El número de segmentos**, si la carcasa de aluminio resultara más gruesa y el tubo no cupiera en el fuselaje.
- **La presión de cámara**, que depende de la tobera. Se calcula en el modelo de cámara.

</td>
</tr>
</table>

> **Resultado de los pasos 8 a 11:** el mismo grano del ejemplo 1: **5 segmentos** de $D$ = 67.4 mm, $d_0$ = 49.6 mm y $L_0$ = 125.8 mm.
>
> **Con este resultado →** el paso 12 calcula el tubo, donde el aluminio sí puede cambiar algo: el espesor del liner.

---

## Paso 12 — Dimensiones del tubo del motor

**Pregunta:** ¿qué diámetro interior debe tener el tubo, si el aluminio necesita un liner más grueso?

**Viene de:** $D$ = 67.4 mm, $L_0$ = 125.8 mm y $N$ = 5 (pasos 8 a 11).

**Qué se obtiene:** las medidas interiores del tubo para varios espesores de liner.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Diámetro interior

Al diámetro del grano se suman el liner y la holgura, una vez por cada lado:

$$D_{int} = D + 2\,e_{liner} + 2\,\delta$$

- $e_{liner}$: espesor del liner.
- $\delta$ = 0.25 mm: holgura radial.

Con el mismo liner del ejemplo 1 (1.0 mm):

$$D_{int} = 67.35 + 2(1.0) + 2(0.25) = 69.9\ \text{mm}$$

#### 2. Efecto de un liner más grueso

| Liner | $D_{int}$ | Exterior con pared de 3 mm |
|---|---|---|
| **1.0 mm** | **69.9 mm** | **75.9 mm** |
| 1.5 mm | 70.9 mm | 76.9 mm |
| 2.0 mm | 71.9 mm | 77.9 mm |

Cada 0.5 mm de liner agrega 1 mm al diámetro del tubo. Los tres casos caben en el fuselaje de 100 mm (interior ≈ 97 mm), con espacio para el soporte.

#### 3. Largo de los granos

Igual que en el ejemplo 1:

$$L_{granos} = 5(125.84) + 4(2) = 637\ \text{mm}$$

La carga volumétrica es la misma: **45 %**.

</td>
<td valign="top">

#### S12.1 · Espesor del liner para aluminio

**Qué se supone.** Se mantiene 1.0 mm, igual que el ejemplo 1, para poder comparar los dos ejemplos con el mismo tubo.

**Por qué se revisa.** Con aluminio, el liner es lo que evita que la pared supere ~150 °C (SD.3). Puede hacer falta más espesor que con acero.

**Por qué estos valores en la tabla:** 1.0 mm (el del ejemplo 1) y dos alternativas más gruesas, de 1.5 y 2.0 mm.

> Un liner de 2 mm solo agrega 2 mm al diámetro del tubo y cabe igual en el fuselaje. La decisión sale de un análisis térmico, que todavía no se ha hecho.

**S12.2 · Pared de 3 mm**

Es un supuesto para comprobar que el tubo cabe en el fuselaje. El espesor real se calcula en la etapa de carcasa con la presión máxima, el factor de seguridad y la resistencia del aluminio a la temperatura de trabajo.

</td>
</tr>
</table>

> **Resultado del paso 12:** tubo de **69.9 mm** de diámetro interior con liner de 1 mm (71.9 mm con liner de 2 mm) y **637 mm** de largo de granos, más tapas y tobera.
>
> **Con este resultado →** termina la geometría. Lo que sigue es comparar con el ejemplo 1 y, más adelante, el modelo de cámara, la carcasa y la tobera.

---

## Comparación con el ejemplo 1

Los dos ejemplos tienen el mismo grano, el mismo propelente y la misma misión. Solo cambia el material de la carcasa.

| Magnitud | Ejemplo 1: acero 304 | **Ejemplo 2: aluminio 6061-T6** |
|---|---|---|
| Resistencia específica | ~26 kN·m/kg | **~102 kN·m/kg** |
| Fracción de propelente supuesta | 0.40 | **0.55** |
| Masa del motor completo | 4.48 kg | **3.26 kg** |
| Estructura del motor | 2.69 kg | **1.47 kg** |
| Masa total del cohete | 9.43 kg | **8.21 kg** |
| Margen de masa | +0.57 kg | **+1.79 kg** |
| Caso pesimista de $\zeta$ | 0.35 → −0.07 kg | **0.45 → +1.07 kg** |
| Grano | 5 × 67.4 / 49.6 / 125.8 mm | Igual |
| Tubo: diámetro interior | 69.9 mm | 69.9 mm (hasta 71.9 mm con liner de 2 mm) |
| Temperatura de la pared | Menos crítica | **Crítica: menos de ~150 °C** |

**Qué se concluye**

- **En masa, el aluminio gana con claridad:** sobra 1.79 kg frente a 0.57 kg, y aun en el caso pesimista queda margen. Con acero, el caso pesimista se pasa del límite.
- **En temperatura, el acero es más tolerante:** el aluminio depende de un buen liner.
- **El grano no cambia:** la elección de material se decide en la etapa de carcasa, con el espesor de pared real y un análisis térmico.

**Pendiente para la etapa de carcasa** (resuelto en el resumen de la verificación, más abajo):

1. **Modelo de cámara:** presión y garganta de la tobera, comunes a los dos ejemplos.
2. **Espesor de pared en aluminio:** con $\sigma_y$ reducida por temperatura y un factor de seguridad de 1.5 a 2.
3. **Análisis térmico del liner:** para asegurar que la pared no supere ~150 °C durante los 1.14 s de combustión y el tiempo posterior.
4. **Masa real de la estructura:** confirmar $\zeta$ ≈ 0.55.

---

## Resumen de la verificación: cámara, carcasa y tobera

Este ejemplo supuso la fracción de propelente $\zeta$ en el paso 6, porque la estructura del motor todavía no estaba diseñada. Las etapas siguientes ([modelo de cámara](04_modelo_camara.md), [carcasa](05_carcasa.md) y [tobera](06_tobera.md)) ya calcularon esas piezas. Esta tabla compara lo supuesto con lo calculado.

| Magnitud | Supuesto en este ejemplo | Calculado | Dónde |
|---|---|---|---|
| Presión máxima | — | **2.50 MPa** (simulado) | Modelo de cámara, paso 15 |
| Garganta de la tobera | — | **26.7 mm** | Modelo de cámara, paso 14 |
| Tubo | Pared de 3 mm supuesta, S12.2 | **76.2 × 3.18 mm**, 6061-T6 | Carcasa, paso 18 |
| Liner | 1.0 mm (hasta 2 mm, S12.1) | **1.0 mm** | Carcasa, paso 18 |
| Pernos M5 por tapa | — | 6 | Carcasa, paso 19 |
| Estructura del motor | 1.47 kg | 2.38 kg (tobera de acero) · **2.07 kg** (tobera de grafito) | Tobera, paso 25 |
| **$\zeta$** | **0.55** | 0.43 · **0.46** | Tobera, paso 25 |
| **Margen de masa** | **+1.79 kg** | +0.88 kg · **+1.19 kg** | Tobera, paso 25 |

**Qué cambia**

- **La $\zeta$ de 0.55 era optimista.** La tapa y la tobera pesan casi lo mismo con cualquier material de tubo, y en un motor tan liviano pesan mucho en proporción (carcasa, S21.2).
- **El aluminio sigue siendo la opción con más margen:** +1.19 kg con tobera de grafito, frente a +0.50 kg del acero (ejemplo 1).
- **El liner de 1 mm se mantiene.** La estimación térmica da ~85 °C en la pared, por debajo de ~150 °C (carcasa, paso 18). Debe confirmarse con termopares en la prueba estática.

---

## Animación interactiva

Esta sección solo funciona en la **versión web**: https://atlasx-rocketry.github.io/motor-solido/ejemplos/ejemplo_2.html#animacion-interactiva

Es el mismo **constructor del grano** del ejemplo 1, porque el grano es el mismo. Se ponen las medidas y se ve cómo se arma, en el orden de los pasos 10, 11 y 12, con el corte transversal, la vista lateral y la curva de área de quemado. Las verificaciones se marcan en rojo cuando una medida no cumple.

El código está en `ejemplos/ejemplo_1_animacion.html`.
