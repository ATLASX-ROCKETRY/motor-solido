# Carcasa — pasos 17 a 21

Este documento diseña la **estructura del motor**: el tubo, los pernos que sujetan las tapas, la tapa delantera y una primera estimación de la tobera. Con esas masas calcula la **fracción de propelente real** $\zeta$, que en los ejemplos 1, 2 y 3 era un supuesto.

Se aplica a los dos materiales:

- **Acero AISI 304**, para los ejemplos 1 (BATES) y 3 (Finocyl).
- **Aluminio 6061-T6**, para el ejemplo 2 (BATES).

Cálculo: `python3 scripts/carcasa.py`. Todas las cuentas son fórmulas escritas en cada paso. **No hay simulación**; la presión llega del modelo de cámara (paso 15, simulado).

**Versión web:** https://atlasx-rocketry.github.io/motor-solido/ejemplos/carcasa.html

## Cómo leer este documento

Cada paso es una hoja dividida en dos columnas:

- **Resolución** (izquierda): qué se calcula, con qué ecuación, qué significa cada término y el resultado.
- **Suposición y análisis** (derecha): qué se supone en esa fila, por qué se acepta y cuánto cambia el resultado si no se cumple. Solo usa lo calculado hasta ese paso.

Al final de cada paso se indica el **resultado** y qué permite calcular en el **paso siguiente**.

**Secuencia:** Datos de entrada → Paso 17 (presión de diseño) → Paso 18 (pared del tubo) → Paso 19 (pernos de las tapas) → Paso 20 (tapa delantera y tobera) → Paso 21 (masa del motor y $\zeta$ real) → Resumen

---

## Datos de entrada — De los documentos anteriores

**Pregunta:** ¿qué datos necesita el diseño de la carcasa?

**Qué se obtiene:** la presión, las medidas de los granos y las propiedades de los materiales.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### Valores heredados

| Símbolo | Nombre | Valor | Origen |
|---|---|---|---|
| $m_0$ | Masa máxima del cohete | 10 kg | Misión común, paso 1 |
| $m_p$ | Masa de propelente | 1.792 kg | Misión común, paso 5 |
| $m_{resto}$ | Resto del cohete, con la carga útil | 4.95 kg | Misión común, paso 6 |
| $m_{estr,max}$ | Estructura máxima del motor | 3.26 kg | Ejemplo 1, paso 6 |
| $D$ | Diámetro del grano | 67.35 mm | Ejemplos 1 a 3 |
| $L_{grano}$ | Largo de propelente | 637 mm (BATES), 540 mm (Finocyl) | Ejemplos 1 y 3 |
| $P_{max}$ | Presión máxima de la cámara | 2.50 MPa (BATES), 2.55 MPa (Finocyl) | Modelo de cámara, paso 15 (simulado) |
| — | Presión con regresión +10 % y $c^*$ +5 % | 2.88 y 2.94 MPa | Modelo de cámara, paso 14 |
| $d_t$ | Diámetro de garganta | 26.7 mm | Modelo de cámara, paso 14 |

#### Materiales

| Propiedad | Acero AISI 304 | Aluminio 6061-T6 |
|---|---|---|
| Límite elástico $\sigma_y$ | 205 MPa | 276 MPa (214 MPa a ~150 °C) |
| Resistencia última $\sigma_u$ | 515 MPa | 310 MPa |
| Densidad $\rho$ | 8000 kg/m³ | 2700 kg/m³ |

</td>
<td valign="top">

#### SD.1 · Propiedades de catálogo

**Qué se supone.** Valores típicos de catálogo: acero 304 recocido y aluminio 6061 en estado T6.

**Por qué se acepta.** Sirven para dimensionar. Antes de fabricar hay que usar el certificado del material que se compre.

**El aluminio caliente.** El valor a ~150 °C es una referencia general de la pérdida de resistencia del 6061-T6 con la temperatura. Está **por verificar** con la ficha técnica del proveedor.

</td>
</tr>
</table>

> **Resultado:** presión máxima de 2.55 MPa (2.94 MPa en el caso desfavorable) y las propiedades de los dos materiales.
>
> **Con este resultado →** el paso 17 fija la presión de diseño.

---

## Paso 17 — Presión de diseño

**Pregunta:** ¿para qué presión se diseña la carcasa?

**Viene de:** $P_{max}$ = 2.55 MPa y el caso desfavorable de 2.94 MPa (datos de entrada).

**Qué se obtiene:** la presión máxima de operación, el factor de seguridad y la presión de la prueba hidrostática.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Variables

| Símbolo | Nombre | Valor |
|---|---|---|
| $P_{MEOP}$ | Presión máxima de operación esperada | **3.0 MPa** |
| $FS$ | Factor de seguridad sobre el límite elástico | **2.0** |
| $P_{dis}$ | Presión a la que el material llega al límite elástico | $FS \cdot P_{MEOP}$ = 6.0 MPa |
| $P_{hidro}$ | Presión de la prueba hidrostática | $1.5\,P_{MEOP}$ = **4.5 MPa** |

#### 2. Por qué 3.0 MPa

Es el caso desfavorable del modelo de cámara (2.94 MPa, con regresión +10 % y $c^*$ +5 % a la vez) redondeado hacia arriba. Queda un 18 % por encima de la presión máxima simulada.

#### 3. Qué significa el factor de seguridad

Con $FS$ = 2, la carcasa solo llegaría a deformarse de forma permanente al **doble** de la presión máxima esperada, es decir, a 6 MPa.

</td>
<td valign="top">

#### S17.1 · Por qué $FS$ = 2

**Qué se supone.** Un factor de 2 sobre el límite elástico.

**Por qué se acepta.** En cohetería amateur se usan valores de 1.5 a 2. Se toma el mayor porque $c^*$ y la velocidad de regresión son provisionales.

**Qué cubre.** Errores en las propiedades del propelente y del material, defectos de fabricación y pequeños picos de presión.

**Qué no cubre.** Un bloqueo de la tobera o una grieta en el grano, que pueden subir la presión mucho más. Se evitan con control de calidad de los granos.

#### S17.2 · Prueba hidrostática

**Qué se supone.** 1.5 veces la presión máxima de operación, con agua, antes de cualquier encendido.

**Por qué se acepta.** Es la práctica habitual para carcasas reutilizables. **Hay que verificar** si el reglamento de LASC pide otro valor o un procedimiento específico.

</td>
</tr>
</table>

> **Resultado del paso 17:** $P_{MEOP}$ = **3.0 MPa**, $FS$ = 2 y prueba hidrostática a **4.5 MPa**.
>
> **Con este resultado →** el paso 18 calcula el espesor de pared del tubo.

---

## Paso 18 — Pared del tubo

**Pregunta:** ¿qué espesor de pared necesita el tubo para resistir la presión, y qué tubo comercial se elige?

**Viene de:** $P_{MEOP}$ = 3.0 MPa y $FS$ = 2 (paso 17), y el diámetro interior mínimo de 69.85 mm (ejemplos, paso 12).

**Qué se obtiene:** el espesor mínimo por presión, los tubos comerciales posibles y la comprobación térmica del aluminio.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Esfuerzo en la pared

La presión empuja la pared hacia afuera. En un tubo de pared delgada el esfuerzo mayor es el **circunferencial** (el que tiende a abrir el tubo a lo largo):

$$\sigma_h = \frac{P\,D_i}{2\,t}$$

- $\sigma_h$: esfuerzo circunferencial en la pared.
- $D_i$: diámetro interior del tubo.
- $t$: espesor de pared.

El esfuerzo **axial** (el que tiende a arrancar las tapas) es la mitad: $\sigma_a = P\,D_i/(4t)$.

#### 2. Espesor mínimo por presión

Se despeja $t$ con $\sigma_h = \sigma_y/FS$:

$$t_{min} = \frac{FS\cdot P_{MEOP}\cdot D_i}{2\,\sigma_y}$$

| Material | $\sigma_y$ | $t_{min}$ |
|---|---|---|
| Acero 304 | 205 MPa | $2 \times 3.0 \times 69.85/(2 \times 205)$ = **1.02 mm** |
| Aluminio 6061-T6, a 150 °C | 214 MPa | **0.98 mm** |

> La presión pide apenas **1 mm** de pared. El espesor real lo deciden la disponibilidad comercial y los pernos de las tapas (paso 19).

</td>
<td valign="top">

#### S18.1 · Pared delgada

**Qué se supone.** La fórmula $\sigma_h = PD_i/2t$ vale si la pared es delgada frente al diámetro.

**Se verifica.** $t/D_i$ < 0.05 en todos los tubos de este paso (el más grueso, 3.18/69.84 = 0.046).

#### S18.2 · Diseño con el aluminio caliente

**Qué se supone.** Para el aluminio se usa el límite elástico a ~150 °C (214 MPa), no el de temperatura ambiente.

**Por qué.** El aluminio pierde resistencia con el calor (SD.1). El diseño debe valer aunque la pared se caliente. La comprobación térmica está en la fila 5.

</td>
</tr>
<tr>
<td valign="top">

#### 3. Tubos comerciales de 76.2 mm (3″) de diámetro exterior

Si el tubo es más delgado, su interior es más grande que el mínimo de 69.85 mm. Como el grano sigue siendo de 67.35 mm, el espacio sobrante se llena con un **liner más grueso**.

| Material | Pared | $D_i$ | Liner | $FS$ fluencia | $FS$ rotura |
|---|---|---|---|---|---|
| Acero 304 | **1.24 mm** | 73.72 mm | 2.94 mm | **2.3** | 5.8 |
| Acero 304 | 1.65 mm | 72.90 mm | 2.53 mm | 3.1 | 7.8 |
| Acero 304 | 2.11 mm | 71.98 mm | 2.07 mm | 4.0 | 10.1 |
| Acero 304 | 3.05 mm | 70.10 mm | 1.13 mm | 5.9 | 14.9 |
| Aluminio 6061-T6 | 1.65 mm | 72.90 mm | 2.53 mm | 3.2 | 4.7 |
| Aluminio 6061-T6 | 2.11 mm | 71.98 mm | 2.07 mm | 4.2 | 6.1 |
| Aluminio 6061-T6 | **3.18 mm** | 69.84 mm | **1.00 mm** | **6.5** | 9.4 |

Los factores se calculan como $\sigma_y/\sigma_h$ (fluencia) y $\sigma_u/\sigma_h$ (rotura), con $\sigma_h$ a 3.0 MPa. Para el aluminio, el de fluencia usa 214 MPa.

</td>
<td valign="top">

#### S18.3 · Por qué tubos de 3″

**Qué se supone.** Tubos de 76.2 mm de diámetro exterior, con los espesores típicos de catálogo (calibres BWG y 1/8″).

**Por qué.** Es la medida comercial más cercana al tubo de ~76 mm calculado en los ejemplos (paso 12), y cabe en el fuselaje de 100 mm.

**Qué falta.** **Confirmar con proveedores** qué medidas se consiguen en Colombia, en qué estado del material y con qué certificado.

> El tubo de aluminio de 3.18 mm da exactamente el interior de 69.84 mm con el liner de 1 mm de los ejemplos.

</td>
</tr>
<tr>
<td valign="top">

#### 4. Tubos elegidos

La elección se hace en el paso 21, con la masa. Se adelanta aquí el resultado para seguir el cálculo con dos tubos concretos:

| | Acero 304 (ejemplos 1 y 3) | Aluminio 6061-T6 (ejemplo 2) |
|---|---|---|
| Tubo | 76.2 × **1.24 mm** | 76.2 × **3.18 mm** |
| $D_i$ | 73.72 mm | 69.84 mm |
| $\sigma_h$ a 3.0 MPa | 89 MPa | 33 MPa |
| $\sigma_h$ en la prueba hidrostática (4.5 MPa) | 134 MPa (65 % de $\sigma_y$) | 49 MPa |

El acero usa el tubo más delgado porque es el único que cierra el presupuesto de masa (paso 21).

</td>
<td valign="top">

#### S18.4 · Por qué se adelanta la elección

El espesor afecta a los pernos (paso 19) y a la masa (paso 21). Se muestran los cálculos de los pasos 19 y 20 para los tubos elegidos, y el paso 21 compara todos los espesores y justifica la elección.

</td>
</tr>
<tr>
<td valign="top">

#### 5. Comprobación térmica del aluminio (orden de magnitud)

Se comprueba si el calor cruza el liner de 1 mm durante la combustión.

**¿Hasta dónde penetra el calor en el liner?** Se usa la profundidad de penetración térmica:

$$\delta \approx \sqrt{\alpha\,t}$$

- $\alpha$ ≈ $1.2\times10^{-7}$ m²/s: difusividad térmica del cartón fenólico.
- $t$ = 1.4 s: duración total de la combustión (modelo de cámara, paso 15).

$$\delta \approx \sqrt{1.2\times10^{-7}\times 1.4} = 0.41\ \text{mm}$$

> Durante la combustión el calor recorre **menos de la mitad del liner**.

**¿Cuánto se calienta la pared después?** Si todo el calor que guarda esa capa pasara al aluminio:

$$\Delta T \approx \frac{\rho_l\,c_l\,\delta\,\overline{\Delta T_l}}{\rho_{Al}\,c_{Al}\,t_{Al}} = \frac{1100 \times 1500 \times 0.0004 \times 700}{2700 \times 900 \times 0.00318} \approx 60\ \text{K}$$

La pared llegaría a unos **85 °C**, por debajo de ~150 °C.

</td>
<td valign="top">

#### S18.5 · Una estimación gruesa

**Qué se supone.**

- Propiedades aproximadas del cartón fenólico: $\rho$ ≈ 1100 kg/m³, $c$ ≈ 1500 J/(kg·K), $\alpha$ ≈ $1.2\times10^{-7}$ m²/s.
- Temperatura media de la capa calentada ≈ 700 K por encima del ambiente.
- El liner no se quema ni se carboniza.

**Por qué sirve.** Solo da el orden de magnitud: el margen es de unos 65 °C.

**Qué falta.** Medir la temperatura de la pared con termopares en la prueba estática. Es el dato que decide si el aluminio sirve.

</td>
</tr>
</table>

> **Resultado del paso 18:** la presión pide ~1 mm de pared. Se eligen tubos de 76.2 mm: **acero 304 de 1.24 mm** y **aluminio 6061-T6 de 3.18 mm**. La pared de aluminio se calentaría a ~85 °C (estimación).
>
> **Con este resultado →** el paso 19 calcula los pernos que sujetan las tapas.

---

## Paso 19 — Pernos de las tapas

**Pregunta:** ¿cuántos pernos hacen falta para que la presión no arranque las tapas?

**Viene de:** $P_{MEOP}$, $FS$ (paso 17) y los tubos elegidos (paso 18).

**Qué se obtiene:** la fuerza sobre cada tapa y el número de pernos radiales.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Fuerza sobre cada tapa

La presión empuja la tapa delantera y la tobera hacia afuera con:

$$F_{tapa} = P_{MEOP}\,\frac{\pi}{4}D_i^2$$

| | Acero ($D_i$ = 73.72 mm) | Aluminio ($D_i$ = 69.84 mm) |
|---|---|---|
| $F_{tapa}$ | **12.8 kN** | **11.5 kN** |

Es como sostener unos 1300 kg en cada tapa.

#### 2. Tres maneras de fallar

Cada tapa se sujeta con pernos radiales M5 que atraviesan la pared. Un perno puede fallar de tres formas:

| Falla | Capacidad de un perno | Qué es |
|---|---|---|
| Corte del perno | $0.6\,\sigma_{u,perno}\,A_s$ | El perno se parte |
| Aplastamiento de la pared | $1.4\,\sigma_y\,d\,t$ | El agujero se ovala |
| Desgarro hacia el borde | $2\,(e - d/2)\,t \cdot 0.6\,\sigma_u$ | La pared se rasga hasta el extremo del tubo |

- $A_s$ = 14.2 mm²: área resistente del perno M5.
- $\sigma_{u,perno}$ = 700 MPa: perno de acero inoxidable A2-70.
- $d$ = 5 mm: diámetro del perno.
- $e$ = 10 mm: distancia del centro del agujero al borde del tubo.

</td>
<td valign="top">

#### S19.1 · Pernos radiales

**Qué se supone.** Tapas sujetas con pernos que atraviesan la pared del tubo y se roscan en la tapa.

**Por qué se acepta.** Es el método más común en motores amateur: no necesita roscar el tubo ni ranuras para anillos.

**Alternativas.** Anillos de retención o rosca en el tubo. Con pared de 1.24 mm no hay espesor para roscar.

#### S19.2 · Factores aproximados

**Qué se supone.**

- Corte = 0.6 × resistencia última.
- Aplastamiento = 1.4 × límite elástico. Para el 6061-T6 coincide con el valor de tablas (~386 MPa).
- $e$ = 2 $d$: la regla habitual para la distancia al borde.

> Son factores de diseño preliminar. Por verificar con normas de uniones (por ejemplo, MMPDS para aluminio).

</td>
</tr>
<tr>
<td valign="top">

#### 3. Número de pernos

$$n = \left\lceil \frac{FS\cdot F_{tapa}}{\min(\text{capacidades})} \right\rceil$$

| | Acero 1.24 mm | Aluminio 3.18 mm |
|---|---|---|
| Corte del perno | 5.96 kN | 5.96 kN |
| Aplastamiento de la pared | **1.78 kN** (manda) | 6.14 kN |
| Desgarro hacia el borde | 5.75 kN | 8.87 kN |
| Mínimo | 1.78 kN | 5.96 kN |
| $n$ calculado | $\lceil 2 \times 12.8/1.78 \rceil$ = **15** | $\lceil 2 \times 11.5/5.96 \rceil$ = 4 → se usan **6** |
| Distancia entre pernos | 15.4 mm (3.1 $d$) | 36.6 mm |
| $FS$ real de la unión | 2.1 | 3.1 |

#### 4. Sección neta del tubo

Los agujeros quitan material. Se revisa el esfuerzo axial en la fila de pernos:

| | Acero | Aluminio |
|---|---|---|
| Área neta | 199 mm² | 634 mm² |
| Esfuerzo | 64 MPa | 18 MPa |
| $FS$ | 3.2 | 11.8 |

</td>
<td valign="top">

#### S19.3 · El acero delgado necesita muchos pernos

Con 1.24 mm de pared, lo que falla primero es el **agujero de la pared**, no el perno. Por eso hacen falta 15 pernos por tapa, separados apenas 3 diámetros (el mínimo habitual).

**Alternativas, por evaluar:**

- Pernos M6: se necesitan 12.
- Un anillo de refuerzo soldado o pegado en cada extremo del tubo.

#### S19.4 · Por qué 6 en el aluminio

El cálculo pide 4, pero se usan 6: así la carga se reparte de forma más pareja y la unión resiste aunque un agujero quede mal hecho.

</td>
</tr>
</table>

> **Resultado del paso 19:** **15 pernos M5** por tapa en el tubo de acero y **6 pernos M5** en el de aluminio. En el acero manda el aplastamiento de la pared delgada.
>
> **Con este resultado →** el paso 20 estima la tapa delantera y la tobera.

---

## Paso 20 — Tapa delantera y tobera

**Pregunta:** ¿cuánto pesan la tapa delantera y la tobera?

**Viene de:** $P_{MEOP}$ y $FS$ (paso 17), $D_i$ (paso 18) y la garganta de 26.7 mm (modelo de cámara, paso 14).

**Qué se obtiene:** el espesor mínimo de la tapa y una estimación de las dos masas.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Tapa delantera

Es un disco de aluminio 6061-T6 que cierra el extremo superior. Como placa circular apoyada en el borde y con presión uniforme, el esfuerzo máximo está en el centro:

$$\sigma_{max} = \frac{3(3+\nu)}{8}\,\frac{P\,a^2}{t^2} \quad\Longrightarrow\quad t_{min} = \sqrt{\frac{3(3+\nu)\,P_{MEOP}\,a^2}{8\,\sigma_y/FS}}$$

- $a$ = $D_i/2$: radio de la tapa.
- $\nu$ = 0.33: coeficiente de Poisson del aluminio.

$$t_{min} = \sqrt{\frac{3(3.33)(3.0\times10^6)(0.0349)^2}{8 \times 138\times10^6}} = 5.7\ \text{mm}$$

La tapa real es más larga, **25 mm**, porque debe alojar las ranuras de los O-rings y los agujeros roscados de los pernos. Aligerada por dentro en un 25 %, pesa **~0.20 kg**.

#### 2. Tobera (estimación preliminar)

Relación de áreas para expansión óptima a 2.5 MPa con $\gamma$ = 1.135: $\varepsilon$ = 4.64. Diámetro de salida: $26.7\sqrt{4.64}$ = **57.5 mm**.

Pieza de acero al carbono:

- tapón de 25 mm que aloja la convergente a 45°;
- garganta de 3 mm de largo;
- divergente a 15° y 57 mm de largo, con pared de 4 mm.

Masa estimada: **~0.62 kg** (aluminio) y **~0.69 kg** (acero, tubo más ancho).

</td>
<td valign="top">

#### S20.1 · Placa apoyada

**Qué se supone.** La tapa está apoyada en el borde, no empotrada.

**Por qué.** Es el caso más desfavorable: una placa empotrada tiene un esfuerzo máximo menor.

#### S20.2 · La tobera todavía no está diseñada

**Qué se supone.** Una geometría cónica típica y acero al carbono.

**Qué falta.** El diseño de la tobera: ángulos, material de la garganta (acero o grafito) y si se recorta la divergente.

**Por qué importa.** Es la pieza más pesada después del tubo. Con un inserto de grafito en un cuerpo de aluminio podría pesar la mitad.

**S20.3 · Expansión óptima.** Supone que el gas sale a la presión atmosférica. Da una relación de áreas de referencia; el valor final sale del diseño de la tobera.

</td>
</tr>
</table>

> **Resultado del paso 20:** tapa delantera de aluminio de **~0.20 kg** (espesor mínimo 5.7 mm) y tobera de acero de **~0.62–0.69 kg** (estimación).
>
> **Con este resultado →** el paso 21 suma todas las piezas y calcula la fracción de propelente real.

---

## Paso 21 — Masa del motor y fracción de propelente real

**Pregunta:** ¿cuánto pesa el motor completo, qué $\zeta$ resulta y cierra el presupuesto de 10 kg?

**Viene de:** los tubos (paso 18), los pernos (paso 19), la tapa y la tobera (paso 20) y los largos de grano de los ejemplos.

**Qué se obtiene:** la masa de la estructura, la $\zeta$ real y el margen para cada ejemplo.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Piezas que se suman

| Pieza | Cómo se calcula |
|---|---|
| Tubo | $\rho\,\frac{\pi}{4}(D_e^2 - D_i^2)\,L_{tubo}$, con $L_{tubo} = L_{grano} + 2(25) + 10$ mm |
| Liner | $\rho_l\,\pi\,\bar D_l\,e_{liner}\,L_{grano}$ |
| Tapa delantera | Paso 20 |
| Tobera | Paso 20 |
| Pernos, O-rings y otros | 4 g por perno + 50 g |

#### 2. Fracción de propelente real

$$\zeta = \frac{m_p}{m_p + m_{estr}} \qquad \text{margen} = m_0 - m_p - m_{estr} - m_{resto}$$

#### 3. Resultados para los tubos elegidos

| | Ej. 1: BATES + acero | Ej. 3: Finocyl + acero | Ej. 2: BATES + aluminio |
|---|---|---|---|
| Tubo | 1.63 kg | 1.40 kg | 1.37 kg |
| Liner | 0.46 kg | 0.39 kg | 0.15 kg |
| Tapa delantera | 0.22 kg | 0.22 kg | 0.19 kg |
| Tobera | 0.69 kg | 0.69 kg | 0.62 kg |
| Pernos y otros | 0.17 kg | 0.17 kg | 0.10 kg |
| **Estructura** | **3.16 kg** | **2.86 kg** | **2.43 kg** |
| **$\zeta$ real** | **0.362** | **0.385** | **0.424** |
| $\zeta$ supuesta en el ejemplo | 0.40 | 0.40 | 0.55 |
| **Margen** | **+0.10 kg** | **+0.40 kg** | **+0.82 kg** |

</td>
<td valign="top">

#### S21.1 · Qué se incluye

**Se incluye:** tubo, liner, tapa delantera, tobera, pernos, O-rings y otros.

**No se incluye:** el soporte del motor en el fuselaje. Está dentro de $m_{resto}$ (misión común, paso 6, *motor mount*).

#### S21.2 · La $\zeta$ supuesta para el aluminio era optimista

El ejemplo 2 supuso $\zeta$ = 0.55. La real sale **0.43**: la tobera de acero y la tapa pesan casi lo mismo con cualquier tubo. En un motor tan liviano, esas piezas fijas pesan mucho en proporción.

> El margen baja de +1.79 kg (ejemplo 2) a **+0.82 kg**. Sigue cerrando.

#### S21.3 · El acero cierra por poco

Con el tubo de 1.24 mm, el ejemplo 1 sobra solo **100 g**. Cualquier pieza más pesada de lo estimado lo deja fuera.

</td>
</tr>
<tr>
<td valign="top">

#### 4. Todos los espesores

Margen de masa para cada tubo comercial del paso 18:

| Tubo | Pernos por tapa | BATES | Finocyl |
|---|---|---|---|
| Acero 1.24 mm | 15 | **+0.10 kg** | **+0.40 kg** |
| Acero 1.65 mm | 11 | −0.31 kg | +0.05 kg |
| Acero 2.11 mm | 9 | −0.78 kg | −0.35 kg |
| Acero 3.05 mm | 6 | −1.74 kg | −1.17 kg |
| Aluminio 1.65 mm | 8 | +1.14 kg | +1.30 kg |
| Aluminio 2.11 mm | 6 | +1.06 kg | +1.23 kg |
| **Aluminio 3.18 mm** | 4 → 6 | **+0.82 kg** | +1.04 kg |

</td>
<td valign="top">

#### S21.4 · Por qué se eligieron esos tubos

- **Acero:** solo el de 1.24 mm cierra con el BATES. El de 1.65 mm cierra por 50 g con el Finocyl.
- **Aluminio:** el de 3.18 mm no es el más liviano, pero:
  - usa el liner de 1 mm de los ejemplos, sin cambiar el tubo del paso 12;
  - necesita menos pernos;
  - tiene más masa de pared para absorber calor (paso 18, fila 5).

> Los tubos de aluminio más delgados dan más margen, pero con un liner de 2 a 2.5 mm. Es una alternativa si la prueba térmica lo permite.

</td>
</tr>
</table>

> **Resultado del paso 21:** $\zeta$ real de **0.36** (ejemplo 1), **0.39** (ejemplo 3) y **0.43** (ejemplo 2). Los tres cierran el presupuesto, con márgenes de **+0.10**, **+0.40** y **+0.82 kg**.
>
> **Con este resultado →** queda el resumen y lo que falta para fabricar.

---

## Resumen de la carcasa

| | Ej. 1: BATES + acero | Ej. 2: BATES + aluminio | Ej. 3: Finocyl + acero |
|---|---|---|---|
| Tubo | 76.2 × 1.24 mm, acero 304 | 76.2 × 3.18 mm, 6061-T6 | 76.2 × 1.24 mm, acero 304 |
| Largo del tubo | 697 mm | 697 mm | 600 mm |
| Liner | 2.94 mm | 1.00 mm | 2.94 mm |
| $FS$ de la pared (fluencia) | 2.3 | 6.5 (a 150 °C) | 2.3 |
| Pernos M5 por tapa | 15 | 6 | 15 |
| Estructura del motor | 3.16 kg | 2.43 kg | 2.86 kg |
| Motor completo | 4.95 kg | 4.22 kg | 4.65 kg |
| **$\zeta$ real** | **0.36** | **0.43** | **0.39** |
| **Margen de masa** | **+0.10 kg** | **+0.82 kg** | **+0.40 kg** |

**Qué se concluye**

- **La presión no es el problema:** pide solo ~1 mm de pared. Lo que decide el tubo es la masa, la unión con pernos y, en el aluminio, la temperatura.
- **El aluminio es la opción más holgada:** casi 1 kg de margen, pocos pernos y un factor de seguridad alto. Su riesgo es térmico, y se resuelve con la prueba estática.
- **El acero cierra, pero sin margen:** necesita el tubo más delgado y 15 pernos por tapa. Con el Finocyl, más corto, el margen sube a 400 g.
- **La tobera es la pieza a mejorar:** pesa ~0.65 kg. Un diseño con inserto de grafito podría ahorrar 0.3 kg en cualquiera de los tres motores.

**Pendiente:**

1. **Tobera:** diseño completo y material de la garganta.
2. **Proveedores:** confirmar los tubos de 76.2 mm disponibles, con certificado del material.
3. **Reglamento:** verificar en LASC los requisitos de la prueba hidrostática y del diseño de la carcasa.
4. **Prueba hidrostática** a 4.5 MPa y **prueba estática** con termopares en la pared.
