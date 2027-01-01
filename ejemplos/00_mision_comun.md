# Misión común — pasos 1 a 7 (parte común)

Estos pasos **no dependen ni del grano ni del material de la carcasa**: el impulso lo
exigen la masa, el apogeo y el arrastre. Se calculan una vez y los usan los tres
ejemplos.

Ecuaciones: [`docs/01_mision_a_geometria.md`](../docs/01_mision_a_geometria.md).
Valores simulados del paso 4: `python3 scripts/paso4_simulacion.py` (ver el recuadro del paso 4).

**Versión web, con animación interactiva:** https://atlasx-rocketry.github.io/motor-solido/ejemplos/mision_comun.html

## Cómo leer este documento

Cada paso es una hoja dividida en dos columnas:

- **Resolución** (izquierda): qué se calcula, con qué ecuación, qué significa cada término y el resultado.
- **Suposición y análisis** (derecha): cada simplificación o dato supuesto en esa fila, por qué se acepta y cuánto cambia el resultado si no se cumple. Solo usa lo calculado hasta ese paso.

Al final de cada paso se indica el **resultado** y qué permite calcular en el **paso siguiente**.

**Secuencia:** Paso 1 (requisitos) → Propelente → Paso 2 (velocidad) → Paso 3 (impulso a mano) → Paso 4 (impulso simulado) → Paso 5 (margen y propelente) → Resumen de estimaciones → Paso 6 (presupuesto de masa común) → Paso 7 (volumen de propelente) → Animación interactiva

---

## Paso 1 — Requisitos de la misión

**Pregunta:** ¿qué decidió el equipo y qué exige la competencia?

**Configuración.** El equipo fijó el diámetro exterior nominal en **10 cm (100 mm)**. Todos los pasos de este documento están calculados para 100 mm. Los requisitos de LASC se cotejaron también con el informe del equipo *Diámetros usuales de motor para una misión de 1.000 m*.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

**Variables de la misión**

| Símbolo | Magnitud | Valor | Origen |
|---|---|---|---|
| $m_0$ | Masa total máxima al despegue, con motor y carga útil | 10 kg | Equipo |
| $h_{ap}$ | Apogeo objetivo | 1000 m AGL | Equipo |
| $D_{cohete}$ | Diámetro exterior nominal del fuselaje | 100 mm | Equipo |

**¿Desde dónde medimos la altura?** Tomamos como cero la elevación de la plataforma. Si $z$ es la coordenada vertical en un mismo sistema de referencia,

$$h_{ap}=\max_t z(t)-z_{\mathrm{plataforma}}.$$

AGL significa altura sobre el terreno. Aquí la referencia es la plataforma [1].

</td>
<td valign="top">

**S1.1 · Qué está fijado y qué falta confirmar**

- **Masa.** Los 10 kg incluyen el vehículo completo, el motor cargado y la carga útil. El equipo confirmó que son un límite máximo, no un objetivo. Los cálculos usan 10 kg, el caso más pesado permitido. No hay un pesaje asociado a esta cifra. De esos 10 kg, al menos 0.8 kg deben ser carga útil (RKT 1.1.2).
- **Apogeo.** Para una masa constante en gravedad uniforme, $\Delta U_g=mg\Delta h$ describe el cambio de energía potencial gravitatoria. El apogeo por sí solo no determina el balance energético del vuelo.
- **Diámetro.** El equipo sustituyó 150 mm por 100 mm. Se trata de la medida exterior nominal del fuselaje. También limita el diámetro máximo del motor, que debe caber dentro del fuselaje. La tolerancia y el diámetro medido quedan pendientes.

</td>
</tr>
<tr>
<td valign="top">

**Requisitos de referencia de LASC [1]**

| Símbolo | Criterio | Referencia |
|---|---|---|
| $(F/W)_{\min}$ | Relación mínima de 5 a 1 | PRS 5.1.4 |
| $L_{riel}$ | Longitud nominal de 4 m para la categoría considerada | FLT 4.4.1 |
| $v_{riel}$ | 30 m/s o más como criterio generalmente aceptado | FLT 4.3.4 |
| $m_{cu,\min}$ | Carga útil mínima de 800 g para 1 km con motor sólido | RKT 1.1.2, tabla 1 |
| $\theta_{lanz}$ | Elevación de lanzamiento de 80° ± 5° | FLT 4.3.1 |
| $SM$ | Margen de estabilidad estática entre 1.5 y 4 calibres durante el ascenso | FLT 4.3.5 y 4.3.6 |

**¿Qué significa la relación empuje/peso?** El peso inicial es $W_0=m_0g$. Para distinguir el criterio reglamentario del comportamiento en cada instante, llamamos $F_{\mathrm{reg}}$ al mayor entre el empuje inicial y el empuje medio, según PRS 5.1.4.

$$R_{\mathrm{reg}}=\frac{F_{\mathrm{reg}}}{W_0},\qquad [R_{\mathrm{reg}}]=\frac{\mathrm{N}}{\mathrm{N}}=1.$$

La relación es adimensional. Usar solo el empuje medio no reproduce la definición completa.

**Empuje mínimo reglamentario.** Con $W_0 = 10 \times 9.81 = 98.1$ N,

$$F_{\mathrm{reg}} \ge (F/W)_{\min}\,m_0\,g = 5 \times 98.1 = 490.5\ \text{N}$$

</td>
<td valign="top">

**S1.2 · Qué comprueba cada regla**

**Empuje y peso.** La relación mínima es obligatoria en la edición citada. No demuestra por sí sola la estabilidad. El promedio durante un intervalo y el empuje en un instante son magnitudes distintas. Tampoco se puede deducir la aceleración instantánea a partir del cociente reglamentario. En mecánica newtoniana, para masa constante, una fuerza neta nula implica velocidad constante, que puede ser distinta de cero [3].

**Riel.** Para la categoría de propulsión sólida con apogeo objetivo de hasta 1500 m, FLT 4.4.1 identifica la base prevista. La sección de 40 × 40 mm se describe en FLT 4.4. La regla FLT 4.4.3 trata de las guías de sujeción. La longitud nominal del riel y el recorrido efectivo de guiado son conceptos distintos.

**Salida.** FLT 4.3.4 define la salida por el primer instante de libertad de giro. El criterio general no garantiza la estabilidad. La alternativa exige un análisis detallado que demuestre estabilidad y una velocidad estrictamente superior a 15 m/s. El valor de 15 m/s queda excluido.

**Ángulo de lanzamiento.** FLT 4.3.1 fija una elevación de 80° ± 5°, no un lanzamiento vertical. Su efecto sobre el impulso se calcula en el paso 4 (S4.1).

**Estabilidad.** FLT 4.3.5 y 4.3.6 piden un margen entre 1.5 y 4 calibres, donde un calibre es el diámetro exterior del fuselaje. No interviene en el impulso: se revisa al diseñar el cohete completo, con la posición del centro de gravedad y del centro de presión.

**Carga útil.** RKT 1.1.2 fija un mínimo y no un máximo. En el pesaje se aceptan hasta un 5 % menos, es decir 760 g. Se adopta 800 g y no se usa esa tolerancia como margen de diseño.

</td>
</tr>
<tr>
<td valign="top">

**Área frontal de referencia**

Para la sección circular del fuselaje, vista a lo largo de su eje,

$$D_{cohete}=10\,\mathrm{cm}=100\,\mathrm{mm}=0.100\,\mathrm{m}.$$

$$A_{ref}=\pi r^2=\frac{\pi D_{cohete}^2}{4}.$$

$$A_{ref}=25\pi\,\mathrm{cm^2}\approx78.54\,\mathrm{cm^2}\approx0.007854\,\mathrm{m^2}.$$

**Comprobación.** El área tiene dimensiones de longitud al cuadrado. En la comparación histórica, la razón de áreas es $(150/100)^2=2.25$. Dividir los valores redondeados da $177/79\approx2.24$. La diferencia proviene del redondeo.

</td>
<td valign="top">

**S1.3 · ¿Qué nos dice el área sobre el arrastre?**

Usamos la sección circular del fuselaje como área de referencia. Esta convención debe acompañar al coeficiente $C_D$ [2].

$$F_D=\frac12\rho v_{rel}^2 C_D A_{ref}.$$

- $\rho$ es la densidad del aire y $v_{rel}$ es la rapidez respecto al aire.
- $C_D$ es adimensional y depende de la geometría, la orientación y el régimen de flujo.
- El producto tiene unidades de $\mathrm{kg\,m/s^2}=\mathrm{N}$.

La razón de áreas solo coincide con la razón de fuerzas de arrastre si también coinciden la densidad, la rapidez relativa y el coeficiente referido a la misma convención de área. Mantener únicamente la velocidad no basta.

</td>
</tr>
<tr>
<td valign="top">

**Referencias bibliográficas**

- [1] Latin American Space Challenge (2026). [Rocket Challenge Standards Manual](https://drive.google.com/file/d/1DaXG9qtbM-zhMkzatPvX9gXicT2ZWJ1p/view), ed. 7, rev. 1, 22 de marzo. Definición de AGL, RKT 1.1.2, FLT 4.3.4, FLT 4.4 y PRS 5.1.4.
- [2] NASA Glenn Research Center. [The Drag Equation](https://www1.grc.nasa.gov/wp-content/uploads/drag-equation.slide_.pdf). Área de referencia y coeficiente de arrastre.
- [3] Ling, S. J., Sanny, J. y Moebs, W. (2016). [University Physics, Volume 1](https://openstax.org/details/books/university-physics-volume-1). OpenStax, caps. 5 y 8. Leyes de Newton y energía potencial.

</td>
<td valign="top">

**Alcance de la verificación**

La edición se identificó en el [portal oficial de LASC](https://www.lasc.space/documentation). Las cláusulas citadas se cotejaron con el PDF oficial enlazado en ese portal. El equipo confirmó que la inscripción de ATLAS X se rige por la edición 7.

Las tres decisiones de misión proceden del equipo. Las referencias [1] a [3] documentan el reglamento y la física, no el origen de las decisiones internas.

</td>
</tr>
</table>

> **Resultado del paso 1:** masa máxima de 10 kg con motor y carga útil, apogeo de 1000 m AGL y diámetro exterior nominal de **100 mm (10 cm)**. LASC exige empuje/peso de 5 a 1 o más ($F_{\mathrm{reg}} \ge$ 490.5 N), carga útil de 800 g o más, riel de 4 m a 80° ± 5° y salida a 30 m/s o más.
>
> **Con este resultado →** queda definida la configuración de referencia de 100 mm. Antes de calcular cuánto impulso hace falta, se fija con qué propelente se va a lograr.

---

## Propelente — KNSB (65 % KNO₃ / 35 % sorbitol)

**Pregunta:** ¿qué propiedades del propelente entran en la cadena de cálculo, y de dónde salen?

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

**Variables**

| Símbolo | Nombre | Valor | Origen |
|---|---|---|---|
| $I_{sp}$ | Impulso específico | 104 s | Modelo termoquímico previo, **provisional** |
| $\rho_{ideal}$ | Densidad teórica: mezcla sin burbujas | 1841 kg/m³ | R. Nakka [4] |
| $\rho_p$ | Densidad estimada del grano colado | 1749 kg/m³ | Supuesto: 95 % del ideal |
| $r$ | Velocidad de regresión: cuántos mm por segundo retrocede la superficie que quema | — | Ley de Vieille |
| $a$, $n$ | Coeficiente y exponente de presión de la ley de Vieille | tabla | R. Nakka [5] |
| $P$ | Presión de la cámara de combustión | — | — |

</td>
<td valign="top">

*Fila de definiciones; las suposiciones de cada valor están en las filas siguientes.*

</td>
</tr>
<tr>
<td valign="top">

**Impulso específico**

$$I_{sp} = \frac{F}{\dot m\, g_0}$$

- $F$: empuje.
- $\dot m$: kg de propelente quemados por segundo.
- $g_0$ = 9.80665 m/s²: gravedad estándar. Se usa por definición, para que $I_{sp}$ quede en segundos.

Mide el impulso que entrega cada unidad de peso de propelente: a mayor $I_{sp}$, menos masa para el mismo impulso. No es una eficiencia energética, que no tiene unidades.

</td>
<td valign="top">

**SP.1 · $I_{sp}$ = 104 s**

Sale del modelo termoquímico del motor de 38 mm de los apuntes, que trabajaba a baja presión y con una tobera pequeña.

- **Estado:** provisional. Los apuntes y las condiciones de ese cálculo no están en el repositorio.
- **Referencia:** Nakka da 151.5 s como valor ideal para KNSB 65/35 [4]. No es comparable directamente, porque un motor real rinde menos que el ideal.
- **Qué implica un valor bajo:** si el motor real rinde más, sobra propelente para llegar al apogeo. A cambio, el motor calculado pesa más, y eso cuenta en contra del máximo de 10 kg. Por eso no se puede llamar "lado seguro" para todo el diseño.
- **Qué significa en números:** cada kg de propelente entrega $I_{sp}\,g_0$ de impulso.
- **Por qué estos tres valores:** 104 s es el valor de trabajo. 95 s representa un motor que rinde ≈10 % menos que el modelo; 120 s, uno con mejor tobera que rinde ≈15 % más. Son escenarios supuestos para ver la sensibilidad, no un rango medido.

| $I_{sp}$ | Impulso por unidad de masa |
|---|---|
| 95 s | 932 N·s/kg |
| **104 s** | **1020 N·s/kg** |
| 120 s | 1177 N·s/kg |

</td>
</tr>
<tr>
<td valign="top">

**Densidad**

$$\rho_p = 0.95\,\rho_{ideal} = 0.95 \times 1841 \approx 1749\ \text{kg/m}^3$$

Al colar el propelente fundido quedan burbujas de aire atrapadas. Por eso el grano real es menos denso que la mezcla teórica.

</td>
<td valign="top">

**SP.2 · Densidad del 95 %**

El 95 % es un valor supuesto. Nakka da 1820 kg/m³ como valor medido típico, cerca del 99 % del ideal [4]. Se mantiene el 95 % hasta medir granos propios. La densidad real depende de cómo se cuele el propelente: temperatura, uso de vacío, vibración.

- **Cómo obtener el valor real:** pesar y medir granos de prueba.
- **Efecto si es menor:** con 90 % ($\rho_p$ = 1657 kg/m³), la misma masa ocupa un 5.6 % más de volumen y el motor resulta más largo.

</td>
</tr>
<tr>
<td valign="top">

**Velocidad de regresión: ley de Vieille**

$$r = a\,P^{\,n}$$

- $r$: velocidad a la que retrocede la superficie que quema [mm/s].
- $P$: presión de cámara [MPa]. A más presión, la llama se acerca a la superficie y la calienta más.
- $a$, $n$: constantes que se miden para cada propelente. Cambian según el rango de presión.

| P [MPa] | a [mm/(s·MPaⁿ)] | n |
|---|---|---|
| 0.10–0.81 | 10.71 | 0.625 |
| 0.81–1.50 | 8.763 | −0.314 |
| **1.50–3.79** | **7.852** | **−0.013** |
| 3.79–7.03 | 3.907 | 0.535 |
| 7.03–10.67 | 9.653 | 0.064 |

**Ejemplo de uso** a 2.5 MPa (dentro del tramo resaltado):

$$r = 7.852 \times 2.5^{-0.013} = 7.852 \times 0.988 = 7.76\ \text{mm/s}$$

</td>
<td valign="top">

**SP.3 · De dónde salen estos valores**

La tabla reproduce los coeficientes publicados por **Richard Nakka** para KNSB 65/35 en su tabla 2, "Values of a and n for various pressure regimes, KNSB" [5]. Los obtuvo quemando varillas de propelente a presión controlada.

- **Verificado:** los cinco tramos se cotejaron con la tabla original y coinciden. En esa tabla la presión es **absoluta**.
- **El cálculo de 7.76 mm/s** es propio: es aplicar la fórmula con los valores del tramo.

**SP.4 · La "meseta" y por qué conviene**

En el tramo de 1.5 a 3.8 MPa el exponente es $n \approx 0$, así que la velocidad casi **no depende de la presión**: con estos coeficientes baja de 7.81 a 7.72 mm/s, cerca de un 1 %. En este documento se le llama meseta.

- **Ventaja:** dentro del tramo, un cambio de presión casi no cambia la velocidad de regresión. Esto no demuestra por sí solo que el motor completo sea estable.
- **Fuera del tramo:** por encima de 3.79 MPa el exponente sube a 0.535 y la velocidad vuelve a crecer con la presión.
- **Supuesto:** el motor va a trabajar dentro de ese tramo. Todavía no se puede comprobar, porque la presión depende del diseño del motor.
- **Límite:** los datos son de un propelente de laboratorio. El del equipo puede diferir por pureza, tamaño de partícula o humedad. Lo correcto es medir $r$ con el propelente propio.

</td>
</tr>
<tr>
<td valign="top">

**Referencias bibliográficas**

- [4] Nakka, R. [Potassium Nitrate-Sorbitol Propellant Chemistry and Performance Characteristics](https://www.nakka-rocketry.net/sorbchem.html). Densidad ideal, densidad colada típica e impulso específico ideal.
- [5] Nakka, R. [KNDX & KNSB Propellants: Burn Rate Experimentation](https://www.nakka-rocketry.net/bntest.html). Tabla 2: valores de $a$ y $n$ para KNSB.

</td>
<td valign="top">

**Estado de los datos**

| Dato | Tipo | Estado |
|---|---|---|
| $I_{sp}$ = 104 s | Modelo previo | Falta la fuente |
| $\rho_{ideal}$ | Bibliográfico | Verificado [4] |
| 95 % del ideal | Supuesto | Falta medir |
| $a$ y $n$ | Bibliográfico | Verificado [5] |
| Trabajar en la meseta | Supuesto | Falta el modelo de cámara |

No hay todavía mediciones propias del equipo.

</td>
</tr>
</table>

> **Resultado:** valores provisionales $I_{sp}$ = 104 s, $\rho_p \approx$ 1749 kg/m³ y $r \approx$ 7.76 mm/s a 2.5 MPa.
>
> **Con este resultado →** ya tenemos datos de entrada para un cálculo preliminar. Habrá que repetirlo cuando se midan los valores propios. El paso 2 empieza a responder **cuánto impulso** necesita la misión, comenzando por la velocidad.

---

## Paso 2 — Velocidad necesaria al apagarse el motor

**Pregunta:** ¿a qué velocidad debe ir el cohete cuando se apaga el motor para seguir subiendo, ya sin empuje, hasta 1000 m?

**Viene del paso 1:** el apogeo $h_{ap} = 1000$ m.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

**La idea física**

Imagina que lanzas una pelota hacia arriba. Cuando sale de tu mano ya nadie la empuja, pero sigue subiendo porque tiene velocidad. La gravedad la frena poco a poco, hasta que se detiene un instante en el punto más alto y empieza a caer.

Al cohete le pasa lo mismo cuando se apaga el motor. Mientras sube ocurren dos cosas a la vez:

- Pierde energía de movimiento, porque va cada vez más lento.
- Gana energía de altura, porque está cada vez más arriba.

Si nada más interviene, lo que pierde de una lo gana de la otra. Con esa igualdad se puede calcular la velocidad que necesita.

</td>
<td valign="top">

**S2.1 · Sin aire**

- **Qué se supone:** el aire no frena al cohete.
- **Por qué se acepta:** permite entender primero la relación entre velocidad y altura con una sola ecuación. El aire se incluye en el paso 4.
- **Qué pasa si no se cumple:** el aire convierte parte de la energía mecánica (movimiento más altura) en calor. La energía total se conserva, pero al cohete le queda menos para subir [6]. A igual altura de apagado, tendría que apagarse **más rápido** que lo calculado aquí.

Al final de este paso se estima si el aire se puede despreciar.

</td>
</tr>
<tr>
<td valign="top">

**Variables**

| Símbolo | Nombre | Unidad |
|---|---|---|
| $v_b$ | Velocidad de apagado (*burnout*): velocidad cuando el motor deja de empujar | m/s |
| $h_b$ | Altura de apagado: altura alcanzada mientras el motor funcionaba | m |
| $h_{ap}$ | Apogeo: altura máxima, donde la velocidad vertical es cero | m |
| $g$ | Aceleración de la gravedad, 9.81 | m/s² |
| $m$ | Masa del cohete después del apagado | kg |

</td>
<td valign="top">

*Fila de definiciones: no hay suposiciones.*

</td>
</tr>
<tr>
<td valign="top">

**De la idea a la ecuación**

La energía de movimiento se llama **cinética** y la de altura, **potencial**. Se comparan dos instantes, el apagado y el apogeo, y se iguala la suma de las dos energías:

$$\underbrace{\tfrac{1}{2}\,m\,v_b^2}_{\text{cinética}} + \underbrace{m\,g\,h_b}_{\text{potencial}} = \underbrace{m\,g\,h_{ap}}_{\text{en el apogeo}}$$

- $\tfrac{1}{2} m v_b^2$: energía cinética en el apagado. Crece con el cuadrado de la velocidad: ir al doble de rápido da cuatro veces más energía.
- $m g h_b$: energía potencial por la altura ya ganada durante la combustión.
- $m g h_{ap}$: energía en el apogeo. Allí el cohete se detiene un instante, así que toda la energía es de altura.

**Despeje, paso a paso**

1. La masa $m$ está en los tres términos. Se divide todo entre $m$:

$$\tfrac{1}{2}\,v_b^2 + g\,h_b = g\,h_{ap}$$

2. Se resta $g\,h_b$ en ambos lados:

$$\tfrac{1}{2}\,v_b^2 = g\,(h_{ap} - h_b)$$

3. Se multiplica por 2 y se saca la raíz cuadrada:

$$v_b = \sqrt{2\,g\,(h_{ap} - h_b)}$$

Lo que cuenta es $h_{ap} - h_b$: la altura que **falta** por subir cuando se apaga el motor.

</td>
<td valign="top">

**S2.2 · Masa constante después del apagado**

- **Qué se supone:** desde el apagado hasta el apogeo, el cohete no pierde masa.
- **Por qué se acepta:** el propelente ya se quemó y nada se separa del cohete antes del apogeo.
- **Qué pasa si no se cumple:** la masa no sería la misma en los dos instantes y no se podría cancelar.

Al cancelarse, sin aire un cohete de 1 kg y uno de 100 kg necesitan la misma velocidad. Con aire ya no: con la misma forma y velocidad, el arrastre frena más al liviano.

**S2.5 · Vuelo vertical**

- **Qué se supone:** el cohete sube recto.
- **Por qué se acepta:** es el caso más simple y basta con una sola altura para describirlo.
- **Qué pasa si no se cumple:** en el apogeo solo se anula la velocidad vertical [7]. Si el cohete va inclinado, conserva velocidad horizontal, y esa energía no se convierte en altura. Necesitaría apagarse más rápido.
- **Qué exige LASC:** el lanzamiento es a 80° ± 5° (FLT 4.3.1). Cuánto cambia el impulso se calcula en el paso 4 (S4.1).

**S2.6 · Apagado instantáneo**

- **Qué se supone:** el motor deja de empujar de golpe.
- **Por qué se acepta:** todavía no se conoce la curva de empuje.
- **Qué pasa si no se cumple:** un motor real pierde empuje poco a poco. Ese empuje final también aporta energía, que esta ecuación no cuenta.

</td>
</tr>
<tr>
<td valign="top">

**Sustitución numérica**

Con $h_b \approx 0$ (ver S2.3):

$$v_b = \sqrt{2 \times 9.81 \times 1000} = \sqrt{19\,620} \approx 140\ \text{m/s}$$

Unidades: $\sqrt{(\text{m/s}^2)\cdot\text{m}} = \sqrt{\text{m}^2/\text{s}^2} = \text{m/s}$. La ecuación es dimensionalmente coherente.

**Para imaginarlo:** 140 m/s son unos 504 km/h.

**La misma ecuación con la pelota.** Si sale de la mano a 5 m/s, la altura que gana es

$$h = \frac{v^2}{2\,g} = \frac{5^2}{2 \times 9.81} \approx 1.27\ \text{m}$$

El cohete va 28 veces más rápido que la pelota y sube unas $28^2 = 784$ veces más. La altura crece con el **cuadrado** de la velocidad.

</td>
<td valign="top">

**S2.3 · Apagado a ras del suelo ($h_b \approx 0$)**

- **Qué se supone:** el motor se apaga cuando el cohete casi no ha subido.
- **Por qué se acepta:** la altura que gana mientras quema depende del motor, que todavía no se conoce.
- **Qué pasa si no se cumple:** en realidad el cohete sube mientras quema, así que le falta menos altura y necesita **menos** velocidad. Este supuesto **sobrestima** $v_b$.

**¿Cuánto importa?** Se repite el cálculo con otra altura de apagado, por ejemplo $h_b$ = 100 m:

$$v_b = \sqrt{2 \times 9.81 \times (1000 - 100)} = \sqrt{17\,658} \approx 133\ \text{m/s}$$

| $h_b$ | $v_b$ |
|---|---|
| 0 m | 140 m/s |
| 100 m | 133 m/s |
| 200 m | 125 m/s |

**Por qué 100 y 200 m:** son escenarios supuestos. Si el motor quemara entre 1 y 3 s y el cohete fuera en promedio a la mitad de 140 m/s (unos 70 m/s), subiría entre 70 y 210 m.

</td>
</tr>
<tr>
<td valign="top">

**¿Qué tan cerca está del vuelo real?**

Los 140 m/s no son un mínimo ni un máximo garantizado. Son una **estimación de referencia**, porque dos simplificaciones empujan en sentidos opuestos:

| Simplificación | En la realidad | Efecto sobre los 140 m/s |
|---|---|---|
| Sin aire (S2.1) | El aire frena | Haría falta más velocidad |
| Apagado a ras del suelo (S2.3) | Ya ha subido algo | Haría falta menos velocidad |

Con lo calculado hasta aquí no se sabe cuál pesa más. Lo resuelve la simulación del paso 4.

**¿Se puede despreciar el aire?** Se estima el arrastre a 140 m/s, con $C_d \approx 0.5$ (supuesto), aire a nivel del mar (1.225 kg/m³) y el área del paso 1:

$$F_D \approx \tfrac12 \rho v^2 C_d A = \tfrac12 (1.225)(140)^2(0.5)(0.00785) \approx 47\ \text{N}$$

> 47 N es casi la mitad del peso del cohete al despegue (98 N): el aire **no** se puede despreciar.

Es el arrastre en un solo instante, el del apagado. Después disminuye, porque el cohete va cada vez más lento. Para saber cuánta altura quita en total hay que seguir todo el vuelo, y eso se hace en el paso 4.

</td>
<td valign="top">

**S2.4 · Gravedad constante**

- **Qué se supone:** $g$ vale lo mismo en todo el vuelo. La energía potencial $m\,g\,h$ solo es válida en ese caso.
- **Por qué se acepta:** 1000 m es muy poco comparado con el radio de la Tierra, $R$ = 6371 km [9].
- **Qué pasa si no se cumple:** habría que usar una fórmula de energía potencial más general.

**Cómo se comprueba.** La gravedad disminuye con el cuadrado de la distancia al centro de la Tierra [8]. Si $g(0)$ es la gravedad en el suelo:

$$g(h) = g(0)\left(\frac{R}{R+h}\right)^2$$

> A 1000 m, $g$ = 0.9997 $g(0)$: cambia 0.03 %. Es despreciable, así que el supuesto es válido.

$g(0)$ no es lo mismo que $g_0$ = 9.80665 m/s², el valor estándar que se usa para definir $I_{sp}$.

</td>
</tr>
<tr>
<td valign="top">

**Referencias bibliográficas**

- [6] Ling, S. J., Sanny, J. y Moebs, W. (2016). [University Physics, Volume 1, sección 8.3](https://openstax.org/books/university-physics-volume-1/pages/8-3-conservation-of-energy). OpenStax. Conservación de la energía mecánica y fuerzas no conservativas.
- [7] Ling, S. J., Sanny, J. y Moebs, W. (2016). [University Physics, Volume 1, sección 4.3](https://openstax.org/books/university-physics-volume-1/pages/4-3-projectile-motion). OpenStax. Altura máxima y componentes de la velocidad.
- [8] NASA Glenn Research Center. [Weight Equation](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/weight-equation/). Gravedad y distancia al centro de la Tierra.
- [9] NASA. [Earth Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html). Radio medio de la Tierra.

</td>
<td valign="top">

**Qué falta confirmar**

- **$C_d \approx 0.5$** es un supuesto. No hay un valor medido ni simulado para la forma de ATLAS X.
- **$h_b$** depende del motor. Se calcula en el paso 4.
- **La masa** no cambia $v_b$ en este modelo. Los 98 N corresponden a los 10 kg máximos del paso 1.

</td>
</tr>
</table>

> **Resultado del paso 2:** $v_b \approx$ **140 m/s** (estimación de referencia, sin aire y con apagado a ras del suelo).
>
> **Con este resultado →** ya sabemos aproximadamente qué velocidad hay que alcanzar. El paso 3 usa $v_b$ para calcular **cuánto impulso** necesita el motor para darle esa velocidad a 10 kg mientras vence la gravedad.

---

## Paso 3 — Impulso estimado a mano

**Pregunta:** ¿qué impulso total debe entregar el motor para llevar 10 kg hasta 140 m/s, sabiendo que mientras empuja la gravedad tira hacia abajo?

**Viene de:** $v_b$ = 140 m/s, estimación de referencia sin aire (paso 2); $m_0$ = 10 kg, riel de 4 m y salida a 30 m/s (paso 1).

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

**Variables**

| Símbolo | Nombre | Unidad |
|---|---|---|
| $p$ | Cantidad de movimiento: masa × velocidad | kg·m/s |
| $I$ | Impulso total: el "empujón" acumulado del motor | N·s |
| $F(t)$ | Empuje del motor en cada instante $t$ | N |
| $\bar F$ | Empuje medio durante la combustión | N |
| $t_b$ | Tiempo de combustión (*burn time*) | s |
| $m_0$ | Masa al despegue | kg |
| $v_b$ | Velocidad de apagado (del paso 2) | m/s |
| $L_{riel}$ | Largo del riel de lanzamiento | m |
| $L_{ef}$ | Recorrido guiado efectivo: distancia que el cohete avanza hasta soltarse del riel | m |
| $v_{riel}$ | Velocidad del cohete al salir del riel | m/s |
| $F_{riel}$ | Empuje del motor mientras el cohete está en el riel | N |

</td>
<td valign="top">

*Fila de definiciones: no hay suposiciones.*

</td>
</tr>
<tr>
<td valign="top">

**Qué es el impulso y de dónde sale la integral**

Imagina un carrito de mercado quieto. Puedes darle un empujón fuerte y corto, o empujarlo suave durante más tiempo, y dejarlo a la misma velocidad. Importan las dos cosas: **cuánta fuerza** y **cuánto tiempo**. El impulso las reúne.

La 2ª ley de Newton, en su forma general, dice que la **fuerza neta** (la suma de todas las fuerzas) cambia la cantidad de movimiento $p = m\,v$ [10]:

$$F_{neta} = \frac{dp}{dt}$$

Si se multiplican ambos lados por un intervalo de tiempo muy pequeño $dt$:

$$dp = F_{neta}\,dt$$

Esto se lee así: **durante un instante $dt$, la fuerza neta cambia la cantidad de movimiento en $F_{neta}\,dt$.**

El empuje $F(t)$ del motor es una de esas fuerzas, y puede cambiar en cada instante. Para saber su efecto total se suman todos sus pequeños aportes $F\,dt$, desde el encendido ($t$ = 0) hasta el apagado ($t = t_b$). Esa suma es una integral, y su resultado es el **impulso del motor**:

$$I = \int_0^{t_b} F(t)\,dt$$

- **Gráficamente:** si se dibuja el empuje contra el tiempo, $F\,dt$ es un rectángulo muy delgado de altura $F$ y ancho $dt$. La integral suma todos los rectángulos, es decir, es el **área bajo la curva de empuje**.
- **Unidades:** N·s, que equivale a kg·m/s, las mismas unidades que la cantidad de movimiento.

**Ejemplo:** un motor que empuja 1000 N durante el primer segundo y 600 N durante el segundo siguiente entrega

$$I = 1000 \times 1 + 600 \times 1 = 1600\ \text{N·s}$$

</td>
<td valign="top">

**¿Impulso y cantidad de movimiento son lo mismo?**

No, aunque tienen las mismas unidades:

- **Cantidad de movimiento:** cómo se mueve el cohete en un instante.
- **Impulso:** lo que una fuerza acumula durante un tiempo.

El impulso de la fuerza **neta** es igual al cambio de cantidad de movimiento [10]. El impulso del motor es solo una parte: el peso también actúa, y se descuenta más abajo.

*Son definiciones: no hay suposiciones.*

</td>
</tr>
<tr>
<td valign="top">

**Empuje medio: qué es y por qué $t_b = I/\bar F$**

El **empuje medio** $\bar F$ es el empuje **constante** que, actuando durante el mismo tiempo $t_b$, daría el mismo impulso que el empuje real [11]. En la gráfica, es la altura de un rectángulo con la misma área y la misma duración que la curva de empuje.

En el ejemplo anterior, el motor da 1600 N·s en 2 s. Un motor que empujara **siempre** 800 N durante 2 s daría lo mismo: $800 \times 2 = 1600$ N·s. Entonces su empuje medio es 800 N:

$$\bar F = \frac{I}{t_b} = \frac{1600\ \text{N·s}}{2\ \text{s}} = 800\ \text{N}$$

En general, por definición:

$$\bar F = \frac{I}{t_b} \quad\Longleftrightarrow\quad I = \bar F\,t_b \quad\Longleftrightarrow\quad t_b = \frac{I}{\bar F}$$

Las tres formas dicen lo mismo. La última responde: **si sé cuánto impulso necesito y con qué empuje medio lo entrego, ¿cuánto tiempo tiene que quemar el motor?**

Es la misma idea que un viaje en carro: para recorrer 160 km a una velocidad media de 80 km/h se tardan 160 / 80 = 2 h.

</td>
<td valign="top">

**¿Tener el mismo empuje medio es comportarse igual?**

No. Dos carros pueden recorrer lo mismo en el mismo tiempo, uno a velocidad constante y otro frenando y acelerando. Con los motores pasa igual: el promedio conserva el impulso, pero **no la forma de la curva**. Por eso el empuje en el riel puede ser distinto del empuje medio (ver S3.4).

*Es una definición: no hay suposiciones.*

</td>
</tr>
<tr>
<td valign="top">

**Idea física: el impulso contra la gravedad**

Si sostienes una mochila en el aire, haces fuerza y aun así no se mueve: tu fuerza solo compensa su peso. Al cohete le pasa algo parecido. Una parte del empuje compensa el peso y solo el resto lo acelera.

En este modelo actúan dos fuerzas: el empuje $F(t)$ hacia arriba y el peso $m_0 g$ hacia abajo. La fuerza neta es la que cambia la cantidad de movimiento:

$$F(t) - m_0\,g = \frac{d(m_0\,v)}{dt}$$

Se integran los dos lados desde el despegue ($t$ = 0, $v$ = 0) hasta el apagado ($t = t_b$, $v = v_b$):

$$\int_0^{t_b} F\,dt \;-\; m_0\,g\,t_b \;=\; m_0\,v_b - 0$$

La primera integral es el impulso $I$. La segunda es sencilla porque el peso es constante: $m_0 g$ por el tiempo $t_b$. Queda:

$$\underbrace{I}_{\text{impulso del motor}} - \underbrace{m_0\,g\,t_b}_{\text{lo que quita la gravedad}} = \underbrace{m_0\,v_b}_{\text{cantidad de movimiento final}}$$

- $I$: impulso del motor.
- $m_0 g t_b$: impulso del peso, llamado **pérdida por gravedad**. Cuanto más dura la combustión, más crece. No es energía que desaparece: es impulso que se resta porque el peso tira hacia abajo.
- $m_0 v_b$: lo que queda como movimiento al apagarse el motor.

</td>
<td valign="top">

**S3.1 · Masa constante (10 kg)**

- **Qué se supone:** la masa vale siempre $m_0$ = 10 kg.
- **Por qué se acepta:** permite hacer la integral a mano. Se usan 10 kg porque es el máximo al despegue.
- **Qué pasa si no se cumple:** al quemar, el propelente sale por la tobera y **el cohete se aliviana**. Acelerarlo cuesta menos, así que este supuesto, por sí solo, **sobrestima** el impulso. Cuánto, se calcula en S3.5.

**S3.2 · Lo que se hereda del paso 2**

- **Qué se supone:** vuelo vertical, gravedad constante, sin aire y $h_b \approx 0$.
- **Por qué se acepta:** es el mismo modelo con el que se calculó $v_b$ = 140 m/s.
- **Qué pasa si no se cumple:** cada supuesto cambia el resultado a su manera:

| Supuesto | Efecto por sí solo |
|---|---|
| Sin aire | Subestima el impulso |
| $h_b \approx 0$ | Sobrestima el impulso |

Como empujan en sentidos opuestos, aquí no se puede decir si el total queda por encima o por debajo del real. Lo resuelve el paso 4.

**S3.6 · Arranque inmediato**

- **Qué se supone:** el cohete empieza a moverse en el mismo instante en que enciende el motor.
- **Por qué se acepta:** con un empuje de muchas veces el peso, la espera es muy corta.
- **Qué pasa si no se cumple:** el impulso gastado antes de moverse no acelera al cohete, y haría falta algo más.

</td>
</tr>
<tr>
<td valign="top">

**Despeje del impulso**

La ecuación tiene dos incógnitas, $I$ y $t_b$. Con la relación del empuje medio, $t_b = I/\bar F$, queda una sola si se elige $\bar F$. Se reemplaza $t_b$:

$$I - m_0 g\,\frac{I}{\bar F} = m_0 v_b$$

Se saca $I$ como factor común:

$$I\left(1 - \frac{m_0 g}{\bar F}\right) = m_0 v_b$$

Y se divide entre el paréntesis:

$$\boxed{I = \frac{m_0\,v_b}{1 - \dfrac{m_0\,g}{\bar F}}}$$

- $m_0 g/\bar F$: fracción del empuje que se gasta en sostener el peso. Es el inverso de la relación empuje/peso.
- $1 - m_0 g/\bar F$: fracción del empuje que **sí acelera** al cohete.

**Lectura física, dentro de este modelo:** si el empuje apenas iguala al peso ($\bar F \to m_0 g$), el denominador tiende a cero y el impulso necesario a infinito. Un motor así solo sostendría el cohete.

</td>
<td valign="top">

**S3.3 · Para qué sirve este cálculo a mano (nota, no es un supuesto)**

Da un **orden de magnitud** con cuentas sencillas.

- Sirve de referencia para el paso 4. Si otro cálculo da distinto, hay que poder **explicar la diferencia**: puede ser un error o un efecto que aquí no se incluyó, como el aire.
- Muestra la física del problema: el impulso tiene una parte que acelera y otra que se pierde contra la gravedad.

</td>
</tr>
<tr>
<td valign="top">

**Elección del empuje medio: criterio del riel**

Mientras el cohete está en el riel, el riel lo guía. Al salir, lo estabilizan las **aletas**, y las aletas solo funcionan si el aire pasa con suficiente velocidad. Por eso se exige una velocidad mínima al salir del riel.

**Cuándo se considera que sale del riel.** LASC lo define como el primer instante en que el cohete queda **libre para girar** (FLT 4.3.4) [1]. Con guías comunes (*rail buttons*), eso pasa al soltarse la última que está **delante del centro de gravedad**. Como esa guía va a cierta altura sobre la cola del cohete, el recorrido guiado $L_{ef}$ es menor que el largo del riel.

Con aceleración constante $a$ a lo largo del recorrido (cinemática):

$$v_{riel}^2 = 2\,a\,L_{ef}$$

La aceleración neta es el empuje menos el peso, dividido por la masa:

$$a = \frac{F_{riel}}{m_0} - g$$

Juntando y despejando el empuje:

$$F_{riel,min} = m_0\left(\frac{v_{riel}^2}{2\,L_{ef}} + g\right)$$

- $v_{riel}^2/(2L_{ef})$: aceleración necesaria para llegar a $v_{riel}$ en el recorrido guiado.
- $+\,g$: aceleración extra para vencer el peso.

Con $v_{riel}$ = 30 m/s (LASC). Como $L_{ef}$ todavía no se conoce, se calcula para varios valores: desde 4.0 m (todo el riel, el caso más favorable) hasta 3.0 m (guía delantera a 1 m de la cola):

| Recorrido guiado $L_{ef}$ | $F_{riel,min}$ |
|---|---|
| 4.0 m (todo el riel) | 1223 N |
| 3.5 m | 1384 N |
| **3.2 m** | **1504 N** |
| 3.0 m | 1598 N |

Se toma $L_{ef}$ = 3.2 m (guía delantera a ≈0.8 m de la cola) y se elige $F_{riel}$ = **1600 N**. Con ese empuje:

$$v_{riel} = \sqrt{2 \times 3.2 \times \left(\frac{1600}{10} - 9.81\right)} = \sqrt{961} \approx 31.0\ \text{m/s} \;\ge 30\ \text{m/s}$$

El cohete tarda $t = 2L_{ef}/v_{riel} = 6.4/31.0 \approx 0.21$ s en recorrer el riel.

Suponiendo empuje constante, el empuje medio es el mismo: $\bar F = F_{riel}$ = 1600 N ($F/W \approx 16$).

</td>
<td valign="top">

**S3.4 · El empuje de 1600 N y el recorrido de 3.2 m**

Son dos supuestos ligados.

- **Recorrido guiado de 3.2 m:** depende de dónde quede el centro de gravedad y de dónde se ponga la guía delantera, que todavía no están definidos. Si la guía va más arriba, el recorrido es menor y hace falta más empuje (ver la tabla).
- **LASC no fija un empuje en el riel.** Pide dos cosas distintas: salir a 30 m/s o más (FLT 4.3.4) y un empuje/peso de 5 a 1 o más (PRS 5.1.4). Los 1600 N salen de **nuestro cálculo** para cumplir la primera.
- **Lo que importa es el empuje de los primeros ≈0.2 s.** Un motor con un empuje inicial alto podría cumplir con un empuje medio menor. Aquí, al suponer empuje constante, ambos coinciden.
- **El empuje real no se elige libremente:** sale de la geometría del grano y de la presión, que todavía no están diseñadas. El motor final tendrá que cumplir $F_{riel} \ge F_{riel,min}$.

> Consecuencia: en la sustitución numérica de este paso, el impulso sale 1491 N·s y el tiempo $t_b = 1491/1600 = 0.93$ s, es decir, menos de 1 s. Con estos supuestos, salir a 30 m/s lleva a un motor de **empuje alto y combustión corta**.

**Cuánto cambia el impulso según el empuje**

Se repite la fórmula del despeje con tres empujes. **Por qué estos valores:** 1200 N es un caso de comparación que **no cumple** la salida a 30 m/s, porque aun usando los 4 m del riel hacen falta 1223 N; 1600 N es el elegido; 2400 N es un motor 50 % más fuerte. Cada fila se calcula así (ejemplo con 1200 N):

- $I = 1400 / (1 - 98.1/1200) = 1400 / 0.918 = 1525$ N·s
- $t_b = I/\bar F = 1525/1200 = 1.27$ s
- Pérdida por gravedad $= m_0 g\,t_b = 98.1 \times 1.27 = 125$ N·s, que es también $I - m_0 v_b = 1525 - 1400$

| $\bar F$ | $I$ | $t_b$ | Pérdida por gravedad $m_0 g\,t_b$ |
|---|---|---|---|
| 1200 N | 1525 N·s | 1.27 s | 125 N·s |
| 1600 N | 1491 N·s | 0.93 s | 91 N·s |
| 2400 N | 1460 N·s | 0.61 s | 60 N·s |

Pasar de 1200 a 2400 N reduce el impulso necesario en:

$$\frac{1525 - 1460}{1525} = \frac{65}{1525} = 0.043 \approx 4\ \%$$

**Por qué pasa:** el impulso que se gasta en sostener el peso es $m_0 g\,t_b$. Un motor más fuerte entrega su impulso **en menos tiempo**: con 2400 N quema 0.61 s en vez de 1.27 s, así que la gravedad actúa durante menos tiempo y se pierden 60 N·s en vez de 125 N·s. La parte útil, $m_0 v_b$ = 1400 N·s, es la misma en los tres casos.

</td>
</tr>
<tr>
<td valign="top">

**Sustitución numérica**

$$I = \frac{10 \times 140}{1 - \dfrac{10 \times 9.81}{1600}} = \frac{1400}{1 - 0.061} = \frac{1400}{0.939} \approx 1491\ \text{N·s}$$

$$t_b = \frac{I}{\bar F} = \frac{1491}{1600} \approx 0.93\ \text{s}$$

Unidades: kg·m/s = N·s, porque 1 N = 1 kg·m/s².

</td>
<td valign="top">

**S3.5 · Corrección por la masa que disminuye**

- **Qué se supone:** la masa baja a ritmo constante, y se usa el promedio entre la inicial y la final.
- **Por qué se acepta:** con empuje constante, el propelente se gasta a ritmo casi constante.
- **Qué pasa si no se cumple:** como en un tanque que se vacía a saltos, el promedio de los extremos ya no sería el promedio real.

El resultado de 1491 N·s supone una masa de 10 kg todo el tiempo (S3.1). Con ese mismo resultado se puede estimar cuánto se aliviana.

**1. Propelente quemado.** Como $I_{sp} = F/(\dot m\, g_0)$, integrando en el tiempo queda $I = m_p\,I_{sp}\,g_0$. Entonces:

$$m_p \approx \frac{1491}{104 \times 9.80665} = 1.46\ \text{kg}$$

**2. Masa media.** El cohete pasa de 10 kg a 10 − 1.46 = 8.54 kg. La masa media es (10 + 8.54)/2 = 9.27 kg.

**3. Nuevo impulso** con la masa media:

> $I = 9.27 \times 140 \,/\, (1 - 9.27 \times 9.81/1600)$ = 1376 N·s

**Por qué baja:** con 10 kg se suponía un cohete con más masa que la real. Hacía falta más impulso para acelerarlo y también más para sostener su peso. Con la masa media, las dos partes bajan y el impulso cae un 8 %.

**¿Es buena la masa media?** Se repite la cuenta con la masa bajando poco a poco. Integrando la 2ª ley con empuje constante [12]:

$$v_b = I_{sp}\,g_0 \ln\frac{m_0}{m_0 - m_p} - g\,t_b$$

> Con $m_p = I/(I_{sp}\,g_0)$ y $t_b = I/1600$, la ecuación se cumple con $I$ = 1382 N·s. La masa media daba 1376: la diferencia es menor al 1 %.

Los 1491 y 1376 N·s son **dos estimaciones de referencia**, no los límites entre los que está el valor real: a las dos les falta el aire.

</td>
</tr>
<tr>
<td valign="top">

**Corrección por la altura ganada al quemar**

El despeje anterior supone $h_b \approx 0$ (S3.2). Con empuje y masa constantes se puede incluir la altura que el cohete gana mientras quema, sin cambiar de modelo. Es el método que usa el informe del equipo *Diámetros usuales de motor para una misión de 1.000 m* (sección 3.5), siguiendo a Nakka.

**1. Aceleración durante la combustión.** Con empuje y peso constantes, la aceleración es constante:

$$a = \frac{\bar F}{m_0} - g = \frac{1600}{10} - 9.81 = 150.19\ \text{m/s}^2$$

**2. Altura en cada fase.** Con aceleración constante, la altura ganada al quemar es $h_b = v_b^2/(2a)$. Después del apagado, la subida libre es $v_b^2/(2g)$ (paso 2). La suma debe dar el apogeo:

$$h_{ap} = \frac{v_b^2}{2a} + \frac{v_b^2}{2g} = \frac{v_b^2}{2}\left(\frac{1}{a} + \frac{1}{g}\right)$$

**3. Despeje de la velocidad de apagado.**

$$v_b = \sqrt{\frac{2\,h_{ap}}{\dfrac{1}{a} + \dfrac{1}{g}}} = \sqrt{\frac{2000}{0.006658 + 0.101937}} = \sqrt{18\,417} \approx 135.7\ \text{m/s}$$

**4. Tiempo e impulso.**

$$t_b = \frac{v_b}{a} = \frac{135.7}{150.19} = 0.904\ \text{s} \qquad I = \bar F\,t_b = 1600 \times 0.904 \approx 1446\ \text{N·s}$$

El cohete sube $h_b = 135.7^2/(2 \times 150.19) \approx 61$ m mientras quema.

</td>
<td valign="top">

**S3.7 · Qué cambia al incluir la altura ganada al quemar**

- **Qué se supone:** lo mismo que en el despeje (masa constante de 10 kg, sin aire, empuje constante), pero sin $h_b \approx 0$.
- **Qué se obtiene:** 1446 N·s en lugar de 1491 N·s, un 3 % menos. Como se anticipó en S3.2, suponer $h_b \approx 0$ sobrestima el impulso.
- **Cuándo importa más:** con empuje bajo la combustión dura más y la altura ganada al quemar es mayor. Con el empuje mínimo de LASC (490.5 N), esta fórmula da **1566 N·s** con $h_b$ ≈ 200 m, el mismo valor del informe del equipo. La fórmula del despeje, con $h_b \approx 0$, daría 1751 N·s.

| $\bar F$ | $I$ con $h_b \approx 0$ | $I$ con altura ganada | $h_b$ |
|---|---|---|---|
| 490.5 N | 1751 N·s | 1566 N·s | 200 m |
| 1600 N | 1491 N·s | 1446 N·s | 61 m |

</td>
</tr>
<tr>
<td valign="top">

**Referencias bibliográficas**

- [10] Ling, S. J., Sanny, J. y Moebs, W. (2016). [University Physics, Volume 1, sección 9.2](https://openstax.org/books/university-physics-volume-1/pages/9-2-impulse-and-collisions). OpenStax. Impulso, cantidad de movimiento y fuerza media.
- [11] NASA Glenn Research Center. [Specific Impulse](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/specific-impulse/). Impulso total, empuje medio e impulso específico.
- [12] Ling, S. J., Sanny, J. y Moebs, W. (2016). [University Physics, Volume 1, sección 9.7](https://openstax.org/books/university-physics-volume-1/pages/9-7-rocket-propulsion). OpenStax. Movimiento de un cohete que pierde masa.

Las reglas de LASC son las de [1], en el paso 1.

</td>
<td valign="top">

**Qué falta confirmar**

- **Recorrido guiado de 3.2 m:** falta definir el centro de gravedad y las guías.
- **Empuje de 1600 N:** falta el diseño del grano y la presión.
- **$I_{sp}$ = 104 s:** valor provisional (ver Propelente).

</td>
</tr>
</table>

> **Resultado del paso 3:** $I \approx$ **1376 y 1491 N·s**, dos estimaciones de referencia, y **1446 N·s** si se incluye la altura ganada al quemar (S3.7). Unos 1400 N·s, con $\bar F$ = 1600 N y $t_b \approx$ **0.9 s**. Es un orden de magnitud: no incluye el aire.
>
> **Con este resultado →** conocemos el orden de magnitud del impulso. El paso 4 agrega lo que aquí se simplificó (aire, masa que disminuye continuamente, altura ganada al quemar) y compara su resultado con estas dos estimaciones para explicar las diferencias.

---

## Paso 4 — Impulso requerido con vuelo simulado

**Pregunta:** ¿qué impulso lleva al cohete **exactamente** a 1000 m, teniendo en cuenta el aire, la masa que disminuye y la altura ganada durante la combustión?

**Viene de:** $m_0$ y $D_{cohete}$ = 100 mm (paso 1), $\bar F$ = 1600 N y las estimaciones de 1376, 1446 y 1491 N·s (paso 3), $I_{sp}$ = 104 s (propelente).

**Valores simulados en este paso.** Las ecuaciones de este paso no se pueden resolver a mano, así que se resuelven con un programa de computador.

- **Quién y con qué:** un programa en Python escrito por Claude (asistente de IA) para este documento. Cualquiera puede ejecutarlo y obtener los mismos números.
- **Dónde está:** en el repositorio, `scripts/paso4_simulacion.py`. Usa las funciones `apogeo` e `impulso_requerido` y los valores base definidos al inicio de `scripts/comun.py`. Los casos inclinados usan la función `apogeo_inclinado` del mismo archivo.
- **Cómo se ejecuta:** `python3 scripts/paso4_simulacion.py`. Imprime una tabla con 13 casos numerados.
- **Qué se varía:** cada caso cambia **una sola variable** respecto del caso base ($D$ = 100 mm, $C_d$ = 0.5, $\bar F$ = 1600 N, $I_{sp}$ = 104 s, $\rho_0$ = 1.225 kg/m³, paso de tiempo de 1 ms, vuelo vertical).

| Caso | Qué cambia respecto del caso base |
|---|---|
| 1 | Nada: caso base |
| 2 | $C_d$ = 0 (sin aire) |
| 3 | $C_d$ = 0.4 |
| 4 | $C_d$ = 0.6 |
| 5 | $\bar F$ = 1200 N |
| 6 | $\bar F$ = 2400 N |
| 7 | $I_{sp}$ = 120 s |
| 8 | $\rho_0$ = 1.0 kg/m³ |
| 9 | Paso de tiempo de 0.2 ms |
| 10 | Apogeo con el impulso de diseño del paso 5 |
| 11 | Vuelo en 2D lanzado a 90° (comprobación del programa 2D) |
| 12 | Vuelo en 2D lanzado a 80° (LASC, FLT 4.3.1) |
| 13 | Vuelo en 2D lanzado a 75° (el extremo de 80° − 5°) |

Todo valor marcado **(simulado, caso N)** sale de esa tabla.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

**Variables**

| Símbolo | Nombre | Unidad |
|---|---|---|
| $h(t)$ | Altura en el instante $t$ | m |
| $v(t)$ | Velocidad vertical | m/s |
| $m(t)$ | Masa del cohete, que baja al quemar | kg |
| $F_D$ | Fuerza de arrastre aerodinámico (*drag*) | N |
| $\rho(h)$ | Densidad del aire a la altura $h$ | kg/m³ |
| $\rho_0$ | Densidad del aire en el sitio de lanzamiento | kg/m³ |
| $H$ | Altura de escala de la atmósfera, 8500 | m |
| $C_d$ | Coeficiente de arrastre del cohete | — |
| $A_{ref}$ | Área frontal de referencia | m² |
| $I_{sp}$ | Impulso específico del propelente | s |
| $g_0$ | Gravedad estándar, 9.80665 (definición de $I_{sp}$) | m/s² |
| $\dot m$ | Gasto másico: kg de propelente quemados por segundo | kg/s |
| $m_p$ | Masa de propelente | kg |

</td>
<td valign="top">

*Fila de definiciones: no hay suposiciones.*

</td>
</tr>
<tr>
<td valign="top">

**Ecuación 1: cinemática**

$$\frac{dh}{dt} = v$$

La altura cambia según la velocidad. Es la definición de velocidad.

**Ecuación 2: 2ª ley de Newton con tres fuerzas**

$$m(t)\,\frac{dv}{dt} = \underbrace{F}_{\text{empuje}} - \underbrace{F_D}_{\text{arrastre}} - \underbrace{m(t)\,g}_{\text{peso}}$$

- $m\,dv/dt$: masa por aceleración, es decir, cómo cambia la velocidad en cada instante.
- $F$: empuje del motor. Vale $\bar F$ mientras quema y 0 después.
- $F_D$: arrastre. Siempre se opone al movimiento.
- $m\,g$: peso. Disminuye a medida que se quema el propelente.

</td>
<td valign="top">

**S4.1 · Vuelo vertical**

- **Qué se supone:** el cohete sube en línea recta.
- **Qué exige LASC:** el lanzamiento es a **80° ± 5°** de elevación (FLT 4.3.1) [1]. El cohete sale inclinado y parte de la velocidad se va en avanzar horizontalmente, no en subir.
- **Cómo se comprobó (simulado, casos 11 a 13):** se agregó al programa un vuelo en 2D. En el riel, el cohete sigue la dirección del riel; al salir, se orienta con su velocidad (giro por gravedad). Sin viento.

| Caso | Elevación | $I_{req}$ simulado | Cambio |
|---|---|---|---|
| 11 | 90° (vertical) | 1523 N·s | — |
| 12 | 80° | 1554 N·s | +2 % |
| 13 | 75° | 1594 N·s | +5 % |

> El caso 11 da lo mismo que el caso 1: el programa 2D reproduce el vertical. Lanzar a 80° exige un 2 % más de impulso, y en el extremo de 75°, un 5 % más. Lo cubre el margen del paso 5.

**Qué no se incluye:** el viento, que inclina aún más la trayectoria.

**S4.2 · Empuje constante**

- **Qué se supone:** el motor empuja siempre $\bar F$ = 1600 N.
- **En la práctica:** el empuje real tiene un arranque, una zona casi constante y una cola.
- **Por qué se acepta:** para el apogeo importa sobre todo el impulso total, no su forma.
- **Cómo se comprobó (simulado, casos 5, 1 y 6):** se cambió solo el empuje y se repitió la simulación completa (integración + bisección). Se usaron los mismos tres empujes que en S3.4: 1200 N (no cumple la salida del riel), 1600 N (el elegido) y 2400 N (un motor 50 % más fuerte).

| Caso | $\bar F$ | $I_{req}$ simulado |
|---|---|---|
| 5 | 1200 N | 1535 N·s |
| 1 | 1600 N | 1523 N·s |
| 6 | 2400 N | 1512 N·s |

> La diferencia entre el empuje más bajo y el más alto es (1535 − 1512)/1535 = 1.5 %.

**Por qué cambia menos que en el paso 3:** un motor más fuerte pierde menos contra la gravedad, como en S3.4. Pero también alcanza más velocidad cerca del suelo, donde el aire es más denso, y pierde más por arrastre. Los dos efectos se compensan en parte.

</td>
</tr>
<tr>
<td valign="top">

**Ecuación 3: la masa disminuye**

$$\frac{dm}{dt} = -\dot m = -\frac{F}{I_{sp}\,g_0} \;\; (t < t_b), \qquad 0 \;\; (t \ge t_b)$$

**De dónde sale:** de la definición de impulso específico, $I_{sp} = F/(\dot m\,g_0)$, despejando $\dot m$. Un propelente con más $I_{sp}$ quema menos masa para el mismo empuje.

Integrando durante toda la combustión:

$$m_p = \frac{I}{I_{sp}\,g_0}$$

</td>
<td valign="top">

**S4.3 · $I_{sp}$ = 104 s**

- **Qué se supone:** el valor provisional del propelente (ver Propelente).
- **Qué papel tiene aquí:** en este paso, el $I_{sp}$ solo decide qué tan rápido se aliviana el cohete.
- **Simulado, caso 7:** se cambió solo $I_{sp}$ a 120 s, el valor alto del rango de SP.1.

> Con $I_{sp}$ = 120 s, $I_{req}$ = 1536 N·s (+0.8 %): efecto pequeño.

Donde sí influye mucho es en la masa de propelente, $m_p = I/(I_{sp}\,g_0)$ (paso 5).

</td>
</tr>
<tr>
<td valign="top">

**El arrastre y la atmósfera**

$$F_D = \tfrac{1}{2}\,\rho(h)\,v^2 \cdot C_d \cdot A_{ref}$$

- $\tfrac{1}{2}\rho v^2$: **presión dinámica**, la "presión" del aire que choca contra el cohete. Crece con el cuadrado de la velocidad.
- $A_{ref}$: área frontal del paso 1, $\pi D_{cohete}^2/4 = \pi (0.100)^2/4$ = 0.00785 m².
- $C_d$: qué tan aerodinámica es la forma: cono, aletas, acabado superficial.

En el código se escribe $v\,|v|$ en lugar de $v^2$ para que el arrastre cambie de sentido si el cohete baja.

$$\rho(h) = \rho_0\,e^{-h/H}$$

El aire es menos denso con la altura. La forma exponencial sale del equilibrio hidrostático con temperatura constante.

**Orden de magnitud:** a 154 m/s (la velocidad máxima simulada, caso 1), $F_D = \tfrac12 (1.225)(154)^2(0.5)(0.00785) \approx$ 57 N, que sobre unos 8.5 kg frena con ≈0.7 g adicionales.

</td>
<td valign="top">

**S4.4 · $C_d$ = 0.5**

- **Qué se supone:** un valor típico de cohetes amateur, que suelen estar entre 0.4 y 0.75.
- **Por qué se acepta:** sin túnel de viento ni CFD no se conoce mejor.
- **Cómo se maneja (simulado, casos 3, 1 y 4):** se corre la simulación con 0.5 y ±20 % (0.4 y 0.6). Ese ±20 % representa la incertidumbre típica de estimar $C_d$ sin ensayos.
- **Por qué la tabla incluye $C_d$ = 0 (simulado, caso 2):** no es un valor posible; sirve para aislar el efecto del aire y compararlo con el cálculo a mano del paso 3.

> ±20 % en $C_d$ → −2.5 % / +2.6 % en $I_{req}$. Con 100 mm el arrastre pesa menos que con 150 mm, y un error en $C_d$ importa menos.

**S4.5 · Aire a nivel del mar**

- **Qué se supone:** $\rho_0$ = 1.225 kg/m³, el aire más denso posible. Es el caso conservador.
- **Simulado, caso 8:** se cambió solo $\rho_0$ a 1.0 kg/m³, que corresponde a un sitio de lanzamiento a unos 1700 m de altitud.

> $\rho_0$ = 1.0 kg/m³: $I_{req}$ = 1488 N·s (−2.3 %).

**S4.6 · Atmósfera exponencial**

Es una aproximación de la atmósfera real.

> A 1000 m da 1.089 kg/m³ contra 1.112 de la atmósfera estándar (−2 %): efecto menor.

</td>
</tr>
<tr>
<td valign="top">

**Método de solución**

Las tres ecuaciones están acopladas (la masa cambia la aceleración, la altura cambia el arrastre) y no tienen solución a mano. Se resuelven por pasos de tiempo:

1. **Integración:** desde $h$ = 0, $v$ = 0, $m = m_0$, se avanza en pasos de $\Delta t$ = 1 ms con el método de Euler: con las fuerzas actuales se calcula la aceleración, con ella la nueva velocidad y con esta la nueva altura.
2. **Apogeo:** la simulación se detiene cuando, ya apagado el motor, la velocidad se vuelve negativa. Esa altura es el apogeo.
3. **Bisección:** se busca el $I$ que da 1000 m. Se prueba un valor; si el apogeo queda corto, se aumenta; si se pasa, se reduce. Cada vez se parte el intervalo a la mitad, hasta converger.

Con cada $I$: $t_b = I/\bar F$ y $\dot m = m_p/t_b$.

</td>
<td valign="top">

**S4.7 · ¿Es suficientemente fino el paso de tiempo?**

Un método numérico solo vale si el resultado no depende del paso de tiempo. **Simulado, casos 1 y 9:** se repitió con un paso 5 veces más chico.

> $\Delta t$ = 1 ms → 1523.2 N·s; $\Delta t$ = 0.2 ms → 1524.2 N·s. La diferencia es 0.07 %: el resultado no depende del paso de tiempo.

**Comprobación con el paso 3**

Sin aire (**simulado, caso 2**) se obtiene 1346 N·s.

| Cálculo a mano del paso 3 | Valor | Diferencia con 1346 |
|---|---|---|
| Masa constante, $h_b \approx 0$ | 1491 N·s | +11 % |
| Masa constante, con la altura ganada al quemar (S3.7) | 1446 N·s | +7 % |
| Masa media, $h_b \approx 0$ | 1376 N·s | +2 % |

- Cada corrección del paso 3 acerca el resultado a la simulación sin aire, en el sentido esperado.
- La simulación y el cálculo a mano coinciden en el orden de magnitud: el código es coherente.

</td>
</tr>
<tr>
<td valign="top">

**Resultados**

| $C_d$ | $I_{req}$ [N·s] | $v_{max}$ [m/s] | $m_p$ [kg] | $t_b$ [s] |
|---|---|---|---|---|
| 0 (sin aire), caso 2 | 1346 | 136 | 1.32 | 0.84 |
| 0.4, caso 3 | 1485 | 150 | 1.46 | 0.93 |
| **0.5, caso 1** | **1523** | **154** | **1.49** | **0.95** |
| 0.6, caso 4 | 1563 | 158 | 1.53 | 0.98 |

Todos los valores de esta tabla son **simulados** con `scripts/paso4_simulacion.py`.

- $I_{req}$: impulso con el que el cohete llega justo a 1000 m (resultado de la bisección).
- $v_{max}$: velocidad máxima; ocurre al apagarse el motor.
- $m_p = I_{req}/(I_{sp}\,g_0)$. Ejemplo: 1523 / (104 × 9.80665) = 1.49 kg.
- $t_b = I_{req}/\bar F$. Ejemplo: 1523 / 1600 = 0.95 s.

</td>
<td valign="top">

**Qué enseña la tabla**

- **El aire cuesta +13 %:** sin aire bastan 1346 N·s; con aire hacen falta 1523. Con el fuselaje de 150 mm costaba +34 %, porque el área frontal era 2.25 veces mayor.
- **Con aire, $v_{max}$ = 154 m/s y no 140:** el aire frena al cohete en la subida libre, así que debe apagarse más rápido. Confirma S2.1.
- **Sin aire, $v_{max}$ = 136 m/s y no 140:** el cohete sube 56 m mientras quema (simulado, caso 2) y necesita menos velocidad. Confirma S2.3.
- **El supuesto más incierto ($C_d$) mueve poco el resultado:** un error razonable en $C_d$ no compromete el diseño.

</td>
</tr>
</table>

> **Resultado del paso 4:** $I_{req}$ = **1523 N·s** ($C_d$ = 0.5; $v_{max}$ = 154 m/s; $t_b$ = 0.95 s), simulado, caso 1. Con lanzamiento a 80°, 1554 N·s (caso 12).
>
> **Con este resultado →** tenemos el impulso que la misión **exige**. El paso 5 le suma un **margen de diseño** para cubrir los supuestos de este paso y, con $I_{sp}$, obtiene la **masa de propelente** que debe cargar el motor.

---

## Paso 5 — Margen de diseño y masa de propelente

**Pregunta:** ¿cuánto impulso debe tener realmente el motor, considerando que los supuestos de los pasos anteriores pueden fallar, y cuánto propelente hace falta para darlo?

**Viene de:** $I_{req}$ = 1523 N·s (paso 4) e $I_{sp}$ = 104 s (propelente).

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

**Variables**

| Símbolo | Nombre | Unidad |
|---|---|---|
| $I_{req}$ | Impulso requerido: el justo para llegar a 1000 m (paso 4) | N·s |
| $\mu$ | Margen de diseño: fracción extra de impulso | — |
| $I_{dis}$ | Impulso de diseño: el que debe entregar el motor | N·s |
| $m_p$ | Masa de propelente | kg |
| $I_{sp}$ | Impulso específico | s |
| $g_0$ | Gravedad estándar, 9.80665 | m/s² |
| $\bar F$ | Empuje medio (del paso 3) | N |
| $t_{b,dis}$ | Tiempo de combustión de diseño | s |

</td>
<td valign="top">

*Fila de definiciones: no hay suposiciones.*

</td>
</tr>
<tr>
<td valign="top">

**Margen de diseño**

$$I_{dis} = (1 + \mu)\, I_{req}$$

- $I_{req}$: lo que la misión exige si todos los supuestos se cumplen.
- $(1+\mu)$: factor que agrega impulso para cubrir lo que salga peor de lo previsto.

**Por qué hace falta:** el paso 4 calculó $I_{req}$ con supuestos ($C_d$, vuelo vertical, sin viento, empuje constante). Si el motor se diseñara con exactamente 1523 N·s, cualquier desviación desfavorable dejaría el cohete por debajo de 1000 m.

$$I_{dis} = 1.20 \times 1523 = 1828\ \text{N·s}$$

</td>
<td valign="top">

**S5.1 · Margen del 20 %**

- **Qué se supone:** un 20 % extra. Es una decisión de ingeniería: cuánta incertidumbre se quiere cubrir.
- **Qué cubre:** un $C_d$ peor, el lanzamiento inclinado, el viento y un cohete más pesado de lo previsto.
- **Con qué holgura queda en los peores casos calculados:**

| Caso peor | $I_{req}$ | Holgura con 1828 N·s |
|---|---|---|
| $C_d$ = 0.6 (caso 4) | 1563 N·s | 17 % |
| Lanzamiento a 75° (caso 13) | 1594 N·s | 15 % |

- **Su costo:** más margen exige más propelente y un motor más pesado, lo que aprieta el presupuesto de masa.

</td>
</tr>
<tr>
<td valign="top">

**Masa de propelente**

De la definición de $I_{sp}$, integrada durante toda la combustión:

$$m_p = \frac{I_{dis}}{I_{sp}\, g_0}$$

- $I_{dis}$: impulso total a entregar.
- $I_{sp}\,g_0$: impulso que entrega cada kg de propelente (N·s/kg = m/s). Se llama **velocidad efectiva de escape**: 104 × 9.81 = 1020 m/s.

$$m_p = \frac{1828}{104 \times 9.80665} = \frac{1828}{1020} = 1.792\ \text{kg}$$

Unidades: N·s / (m/s) = (kg·m/s) / (m/s) = kg.

</td>
<td valign="top">

**S5.2 · Qué tanto depende de $I_{sp}$**

La masa de propelente es inversamente proporcional al $I_{sp}$. Se usan los mismos tres valores de SP.1 (95, 104 y 120 s) y la misma fórmula, $m_p = 1828/(I_{sp} \times 9.81)$.

| $I_{sp}$ | $m_p$ |
|---|---|
| 95 s | 1.96 kg |
| **104 s** | **1.79 kg** |
| 120 s | 1.55 kg |

> Un error de ±10 % en $I_{sp}$ cambia la masa de propelente ±10 %. Es la incertidumbre más importante de este paso.

</td>
</tr>
<tr>
<td valign="top">

**Tiempo de combustión de diseño**

Con la definición de empuje medio del paso 3, $t_b = I/\bar F$, aplicada al impulso de diseño:

$$t_{b,dis} = \frac{I_{dis}}{\bar F} = \frac{1828\ \text{N·s}}{1600\ \text{N}} = 1.14\ \text{s}$$

- $I_{dis}$: impulso de diseño, de este paso.
- $\bar F$: empuje medio elegido en el paso 3 para salir del riel a 30 m/s.
- $t_{b,dis}$: cuánto tiempo debe quemar el motor para entregar $I_{dis}$ con ese empuje.

Unidades: N·s / N = s.

</td>
<td valign="top">

**S5.4 · El margen se entrega quemando más tiempo**

El empuje de 1600 N se mantiene porque lo fija la salida del riel (paso 3). Por eso el 20 % extra de impulso no se consigue empujando más fuerte, sino **quemando más tiempo**.

- **Comparación:** para $I_{req}$ hacían falta $1523/1600$ = 0.95 s; con el margen, 1.14 s.
- **Supuesto heredado:** empuje constante (S4.2). En el motor real el empuje variará y este tiempo es un valor medio.

</td>
</tr>
<tr>
<td valign="top">

**Clase del motor**

Los motores se clasifican por impulso total. Cada letra duplica el rango de la anterior [13]:

| Clase | Impulso total |
|---|---|
| J | 640.1–1280 N·s |
| **K** | **1280.1–2560 N·s** |
| L | 2560.1–5120 N·s |

Con 1828 N·s el motor es **clase K**.

**Apogeo con el margen (simulado, caso 10):** con el mismo programa del paso 4 y el impulso $I_{dis}$, el cohete llega a **1344 m** en vuelo vertical. Los 344 m de exceso son el margen expresado en altura. Lanzado a 80°, llega a 1299 m (caso 12).

</td>
<td valign="top">

**S5.3 · Qué implica un motor clase K**

Es un motor de cohetería de **alta potencia**. Antes de volarlo hacen falta:

- pruebas estáticas en banco con distancia de seguridad,
- prueba hidrostática de la carcasa,
- los permisos que exija la normativa local.

**Diámetros usuales en clase K.** Tripoli señala como típicos 54, 75 y 98 mm [13]. Es una convención del mercado: LASC no fija el diámetro del motor. El diámetro se decide en cada ejemplo, y debe caber en el fuselaje de 100 mm.

</td>
</tr>
<tr>
<td valign="top">

**Referencias bibliográficas**

- [13] Tripoli Rocketry Association. [Getting Started](https://tripoli.org/content.aspx?page_id=22&club_id=795696&module_id=755703). Clases de motor por impulso total y diámetros típicos por clase. Citada según el informe del equipo *Diámetros usuales de motor para una misión de 1.000 m*; no se abrió desde esta sesión.

Las reglas de LASC son las de [1], en el paso 1.

</td>
<td valign="top">

**Qué falta confirmar**

- **$I_{sp}$ = 104 s:** valor provisional; domina la incertidumbre de $m_p$.
- **Margen del 20 %:** decisión de ingeniería; revisar cuando haya simulación con viento.
- **Diámetro del motor:** se decide en cada ejemplo (54 o 75 mm, por ejemplo), dentro del fuselaje de 100 mm.

</td>
</tr>
</table>

> **Resultado del paso 5:** $I_{dis}$ = **1828 N·s** (clase K), $m_p$ = **1.792 kg** de propelente, $t_{b,dis}$ = **1.14 s** con 1600 N.
>
> **Con este resultado →** sabemos cuánto propelente lleva el motor. El paso 6 verifica si **cabe en el presupuesto de 10 kg** junto con la estructura del motor y el resto del cohete.

---

## Resumen de estimaciones

Pasos 1 a 5. Hasta aquí aparecieron varias cifras de impulso, empuje, tiempo y masa. Algunas son **estimaciones intermedias**, que sirvieron para entender el problema o comprobar el método. Otras son los **valores de diseño**, que pasan a los pasos siguientes. Este cuadro las reúne y dice para qué sirve cada una.

**Impulso**

| Valor | Dónde | Qué es | Uso |
|---|---|---|---|
| 1491 N·s | Paso 3 | A mano, sin aire, masa constante de 10 kg, $h_b \approx 0$ | Referencia |
| 1446 N·s | Paso 3, S3.7 | A mano, sin aire, masa constante, con la altura ganada al quemar | Referencia |
| 1376 N·s | Paso 3, S3.5 | A mano, sin aire, masa media de 9.27 kg | Referencia |
| 1346 N·s | Paso 4 (simulado, caso 2) | Sin aire ($C_d$ = 0) | Comprobación del método |
| 1485–1563 N·s | Paso 4 (simulado, casos 3 y 4) | Con $C_d$ entre 0.4 y 0.6 | Rango de incertidumbre |
| 1554 y 1594 N·s | Paso 4 (simulado, casos 12 y 13) | Lanzamiento a 80° y a 75° | Efecto del ángulo de LASC |
| 1523 N·s | Paso 4 (simulado, caso 1) | **$I_{req}$**: con $C_d$ = 0.5, justo para 1000 m | Lo que exige la misión |
| **1828 N·s** | Paso 5 | **$I_{dis}$** = 1.20 × 1523, con margen | ✅ **Diseño del motor** |

**Empuje**

| Valor | Dónde | Qué es | Uso |
|---|---|---|---|
| 490.5 N | Paso 1 | Mínimo reglamentario $F/W \ge 5$ (LASC, PRS 5.1.4) | Superado por el criterio de salida del riel |
| 1504 N | Paso 3 | Mínimo para salir del riel a 30 m/s con 3.2 m guiados | Requisito |
| **1600 N** | Paso 3 | Empuje elegido, $\bar F = F_{riel}$ | ✅ **Diseño (provisional)** |

**Tiempo de combustión** ($t_b = I/\bar F$)

| Valor | Dónde | Qué es | Uso |
|---|---|---|---|
| 0.93 s | Paso 3 | 1491 / 1600 | Referencia |
| 0.95 s | Paso 4 (simulado, caso 1) | 1523 / 1600 | Lo que exige la misión |
| **1.14 s** | Paso 5 | 1828 / 1600, con el impulso de diseño | ✅ **Diseño** |

**Velocidad**

| Valor | Dónde | Qué es | Uso |
|---|---|---|---|
| 140 m/s | Paso 2 | Velocidad de apagado sin aire y con $h_b \approx 0$ | Estimación de referencia |
| 136 m/s | Paso 3, S3.7 | Velocidad de apagado sin aire, con la altura ganada al quemar | Referencia |
| 154 m/s | Paso 4 (simulado, caso 1) | Velocidad máxima con aire | Resultado del vuelo |
| 31 m/s | Paso 3 | Salida del riel con 1600 N | Cumple LASC (≥ 30 m/s) |

**Masa**

| Valor | Dónde | Qué es | Uso |
|---|---|---|---|
| 10 kg | Paso 1 | Masa máxima al despegue $m_0$ | Requisito |
| 9.27 kg | Paso 3, S3.5 | Masa media durante la combustión | Referencia |
| 1.46 kg | Paso 3, S3.5 | Propelente estimado a mano | Referencia |
| 1.49 kg | Paso 4 (simulado, caso 1) | Propelente para $I_{req}$, sin margen | Referencia |
| **1.792 kg** | Paso 5 | Propelente para $I_{dis}$ | ✅ **Diseño del motor** |

Los valores marcados con ✅ son los que usan los pasos 6 y 7 y los ejemplos. Los marcados como **simulado** salen de `scripts/paso4_simulacion.py` (caso indicado); el resto sale de cálculos escritos en cada paso.

---

## Paso 6 — Presupuesto de masa (parte común)

**Pregunta:** si el propelente pesa 1.792 kg, ¿cuánto puede pesar como máximo la estructura del motor para que el cohete completo no supere los 10 kg?

**Viene de:** $m_0$ = 10 kg y carga útil ≥ 0.8 kg (paso 1), y $m_p$ = 1.792 kg (paso 5).

La parte que depende del material de la carcasa ($\zeta$ supuesto y margen final) está en cada ejemplo. Aquí se calcula lo común a los tres.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

**Variables**

| Símbolo | Nombre | Unidad |
|---|---|---|
| $m_{resto}$ | Masa asignada a todo lo que no es el motor, con la carga útil | kg |
| $m_{motor}$ | Masa del motor completo: propelente + carcasa + tapas + tobera + liner | kg |
| $\zeta$ | Fracción de propelente: $m_p/m_{motor}$ | — |
| $m_{desc}$ | Masa en el descenso (sin propelente) | kg |
| $v_{desc}$ | Velocidad de descenso con paracaídas | m/s |
| $C_{D,par}$ | Coeficiente de arrastre del paracaídas | — |
| $A_{par}$ | Área del paracaídas | m² |

</td>
<td valign="top">

*Fila de definiciones: no hay suposiciones.*

</td>
</tr>
<tr>
<td valign="top">

**Masa del resto del cohete**

El equipo asignó **4.95 kg** a todo lo que no es el motor, **con la carga útil incluida**. Para comprobar que esa asignación alcanza con el fuselaje de 100 mm, se estiman las piezas:

| Componente | Masa estimada |
|---|---|
| Tubo de fuselaje (~1.35 m, fibra de vidrio) | 1.18 kg |
| Cono de nariz | 0.40 kg |
| Aletas | 0.45 kg |
| Soporte del motor | 0.35 kg |
| Recuperación | 0.85 kg |
| Aviónica | 0.50 kg |
| Carga útil (mínimo de LASC, RKT 1.1.2) | 0.80 kg |
| **Total estimado** | **4.53 kg** |
| **Asignación del equipo, $m_{resto}$** | **4.95 kg** |

La estimación cabe en la asignación con **0.42 kg** de holgura. El cálculo sigue con la asignación de 4.95 kg, que es la decisión del equipo.

</td>
<td valign="top">

**S6.1 · Masas estimadas, no medidas**

- **Qué se supone:** valores típicos para un cohete de 100 mm de unos 1.75 m de largo. Se escalaron desde la versión de 150 mm.
- **Ejemplo de cómo se estimó:** un tubo de fibra de vidrio de 100 mm con 1.5 mm de pared tiene una sección de $\pi \times 0.100 \times 0.0015 = 4.7 \times 10^{-4}$ m². Con 1850 kg/m³ pesa ≈0.87 kg por metro, y 1.35 m dan ≈1.18 kg.
- **Carga útil:** los 0.8 kg son el mínimo de LASC y van dentro de los 4.95 kg, por decisión del equipo.
- **Qué falta:** reemplazar las estimaciones por masas reales cuando el equipo de estructuras defina materiales.

</td>
</tr>
<tr>
<td valign="top">

**Verificación del paracaídas**

En el descenso, a velocidad constante, el arrastre del paracaídas iguala al peso:

$$\tfrac{1}{2}\,\rho_0\, v_{desc}^2\, C_{D,par}\, A_{par} = m_{desc}\, g \;\Longrightarrow\; A_{par} = \frac{2\, m_{desc}\, g}{\rho_0\, C_{D,par}\, v_{desc}^2}$$

- Lado izquierdo: arrastre (misma forma que en el paso 4).
- Lado derecho: peso del cohete vacío, $m_{desc} = 10 - 1.792 = 8.21$ kg.

$$A_{par} = \frac{2 \times 8.21 \times 9.81}{1.225 \times 1.5 \times 5.5^2} = 2.90\ \text{m}^2 \;\Rightarrow\; \varnothing = \sqrt{\frac{4 A_{par}}{\pi}} = 1.92\ \text{m}$$

</td>
<td valign="top">

**S6.2 · Descenso a 5.5 m/s**

- **Qué se supone:** una velocidad de aterrizaje segura habitual. Equivale a dejar caer el cohete desde ≈1.5 m.
- **Por qué estos valores en la tabla:** se varía ±1 m/s alrededor de 5.5 m/s, para ver cuánto cambia el paracaídas si el equipo decide bajar más lento o más rápido.

| $v_{desc}$ | Diámetro del paracaídas |
|---|---|
| 4.5 m/s | 2.35 m |
| **5.5 m/s** | **1.92 m** |
| 6.5 m/s | 1.63 m |

**S6.3 · $C_{D,par}$ = 1.5 y masa del paracaídas**

- El coeficiente depende del tipo de paracaídas y del área que se tome como referencia. Debe salir del fabricante o de pruebas.
- Se estima que un paracaídas de 1.9 m pesa ≈0.4 kg, así que cabe en los 0.85 kg de recuperación.

</td>
</tr>
<tr>
<td valign="top">

**Fracción de propelente mínima**

La masa total es la suma del motor y del resto. El motor pesa $m_p/\zeta$:

$$m_0 = \frac{m_p}{\zeta} + m_{resto} \quad\Longrightarrow\quad \boxed{\zeta_{min} = \frac{m_p}{m_0 - m_{resto}}}$$

- $m_0 - m_{resto}$: masa máxima disponible para el motor completo.
- $\zeta_{min}$: la menor fracción de propelente que aún cabe en 10 kg.

$$\zeta_{min} = \frac{1.792}{10 - 4.95} = \frac{1.792}{5.05} = 0.355$$

Masa máxima de la estructura del motor: $5.05 - 1.792 = 3.26$ kg.

</td>
<td valign="top">

**S6.4 · Qué tanto depende de $m_{resto}$**

Si el resto del cohete pesa más, queda menos masa para el motor y este tiene que ser más eficiente.

**Por qué estos valores:** 4.53 kg es la estimación de piezas de este paso; 4.75 y 5.15 kg son la asignación con 200 g menos y más (error típico de estimación); 5.45 kg es un caso en que el resto se pasa 500 g.

| $m_{resto}$ | $\zeta_{min}$ |
|---|---|
| 4.53 kg (estimación) | 0.328 |
| 4.75 kg | 0.341 |
| **4.95 kg (asignación)** | **0.355** |
| 5.15 kg | 0.370 |
| 5.45 kg | 0.394 |

> Cada 100 g extra en el resto del cohete suben $\zeta_{min}$ unos 0.007.

</td>
</tr>
</table>

> **Resultado del paso 6:** $\zeta_{min}$ = **0.355**. La estructura del motor (carcasa + tapas + tobera + liner) no puede pesar más de **3.26 kg**.
>
> **Con este resultado →** tenemos el límite de masa que cada ejemplo debe respetar según su material. El paso 7 calcula **cuánto espacio** ocupa el propelente, que es el dato con el que empieza la geometría del grano.

---

## Paso 7 — Volumen de propelente

**Pregunta:** ¿cuánto espacio ocupan los 1.792 kg de propelente?

**Viene de:** $m_p$ = 1.792 kg (paso 5) y $\rho_p$ = 1749 kg/m³ (propelente).

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

**Variables**

| Símbolo | Nombre | Unidad |
|---|---|---|
| $V_p$ | Volumen de propelente | m³ (o cm³) |
| $m_p$ | Masa de propelente | kg |
| $\rho_p$ | Densidad real del grano | kg/m³ |

**Ecuación**

$$V_p = \frac{m_p}{\rho_p} = \frac{1.792\ \text{kg}}{1749\ \text{kg/m}^3} = 1.025 \times 10^{-3}\ \text{m}^3 = 1025\ \text{cm}^3$$

Es la definición de densidad: masa por unidad de volumen. 1025 cm³ es un poco más de un litro.

</td>
<td valign="top">

**S7.1 · Hereda la densidad del 95 %**

El volumen depende directamente de la densidad supuesta (SP.2). Se prueba un colado peor (90 %) y uno mejor (98 %) que el supuesto.

> Con 90 %: 1082 cm³ (+5.6 %). Con 98 %: 993 cm³ (−3 %).

**S7.2 · Es solo el propelente**

El motor ocupa más espacio que esto, porque el grano tiene un núcleo hueco por donde salen los gases. La relación entre ambos (carga volumétrica) depende de la geometría del grano y se calcula en cada ejemplo.

</td>
</tr>
</table>

> **Resultado del paso 7:** $V_p$ = **1025 cm³**.
>
> **Con este resultado →** termina la parte común. Cada ejemplo toma $V_p$ y lo convierte en medidas reales: diámetro del grano, núcleo, largo y número de segmentos (pasos 8 a 12), con su propio material y geometría.

---

## Resumen de la cadena común

| Paso | Resultado | Pasa a |
|---|---|---|
| 1 · Requisitos | $m_0$ = 10 kg como máximo, $h_{ap}$ = 1000 m, $D$ = 100 mm, riel de 4 m a 80° ± 5°, salida a 30 m/s, $F/W \ge 5$, carga útil ≥ 0.8 kg | todos |
| Propelente | $I_{sp}$ = 104 s, $\rho_p$ = 1749 kg/m³ | 4, 5, 7 |
| 2 · Velocidad | $v_b \approx$ 140 m/s (estimación de referencia) | 3 |
| 3 · Impulso a mano | $\bar F$ = 1600 N; $I \approx$ 1376, 1446 y 1491 N·s (estimaciones de referencia) | 4 |
| 4 · Impulso simulado | $I_{req}$ = 1523 N·s (1554 N·s a 80°) | 5 |
| 5 · Margen | $I_{dis}$ = 1828 N·s, $m_p$ = 1.792 kg, $t_{b,dis}$ = 1.14 s | 6, 7 |
| 6 · Masa | $\zeta_{min}$ = 0.355 (estructura ≤ 3.26 kg) | cada ejemplo |
| 7 · Volumen | $V_p$ = 1025 cm³ | cada ejemplo |

---

## Animación interactiva

Esta sección solo funciona en la **versión web** del documento: https://atlasx-rocketry.github.io/motor-solido/ejemplos/mision_comun.html#animacion-interactiva

Muestra el vuelo del cohete con los vectores de empuje, arrastre y peso en cada instante, gráficas de altura, velocidad y fuerzas (con aire y sin aire) sincronizadas con el vuelo, la escalera de estimaciones del cálculo preliminar al de diseño, y verificaciones que se marcan en rojo cuando algo falla (salida del riel, apogeo, empuje/peso). Los valores base son los de este documento (100 mm). Tiene deslizantes para cambiar los datos de la misión ($m_0$, $h_{ap}$, $D_{cohete}$, $\bar F$, $L_{ef}$, $C_d$, $\rho_0$, $I_{sp}$ y $\mu$). Con cada cambio recalcula los resultados de los pasos 2 a 5 e indica el origen de cada uno:

- **A mano:** fórmulas de los pasos 2, 3 y 5.
- **Simulado:** calculado en el navegador con las mismas ecuaciones y el mismo método que `scripts/comun.py` (Euler con pasos de 1 ms y bisección del impulso).

El código de la animación está en `ejemplos/mision_comun_animacion.html`.
