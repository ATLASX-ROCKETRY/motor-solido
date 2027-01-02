# Ejercicios — Diseña tu propio motor

Esta sección es para **aprender diseñando**. Cada estudiante rehace la cadena de diseño desde el paso 1 con su propio código y luego diseña una variante del motor. No hay casillas para poner un valor y ver el resultado: cada paso se resuelve **escribiendo un cuaderno de Colab**, explicándolo en un documento y entregándolo por pull request. El cuaderno y el documento quedan como **commits a tu nombre** en el repositorio.

Se empieza desde el paso 1 aunque la misión común ya esté resuelta: si el equipo cambia un requisito (por ejemplo, baja la masa), basta con cambiar `ejercicios/mision.json` y volver a ejecutar los cuadernos.

**Columnas:** Qué tienes que hacer | Pistas y comprobación

## Cómo leer este documento

- **Qué tienes que hacer** (izquierda): el objetivo del paso, la teoría que hay que leer, la plantilla de Colab y lo que el cuaderno debe imprimir.
- **Pistas y comprobación** (derecha): por dónde empezar, qué revisa la comprobación automática y preguntas para pensar, que se responden en tu documento con números de tu cuaderno.

**Secuencia:** Elige tu motor → Cómo entregar un paso → Paso 1 → Paso 2 → Paso 3 → Paso 4 → Paso 5 → Paso 6 → Paso 7 → Pasos 8 a 11 → Pasos F1 a F3 → Paso 12 → Cómo se revisa

---

## Elige tu motor

Los pasos 1 a 7 son iguales para todas. Desde el paso 8 cada una diseña **una variante**. Escribe su código en el archivo `variante.txt` de tu carpeta.

| Variante | Grano | Carcasa | ¿Tiene solución en la guía? |
|---|---|---|---|
| **E1** | BATES | Aluminio 6061-T6 | Sí: el [ejemplo 2](ejemplo_2_bates_al6061.md). Ábrelo **solo al terminar**, para comparar |
| **E2** | Finocyl | Aluminio 6061-T6 | **No.** Es un diseño nuevo: tu resultado puede entrar a la guía |
| **E3** | BATES de 4 segmentos | Acero AISI 304 | **No.** El [ejemplo 1](ejemplo_1_bates_acero304.md) usa 5 segmentos; aquí se estudia qué pasa con 4 |

Después del paso 12, cada variante se verifica con el modelo de cámara, la carcasa y la tobera (pasos 13 a 25), adaptando sus scripts a tu geometría.

## Cómo entregar un paso

1. **Abre la plantilla** con el enlace "Abrir en Colab" del paso.
2. **Guarda tu borrador en Drive:** *Archivo → Guardar una copia en Drive*, en la carpeta del equipo. Ahí puedes trabajar, probar y equivocarte.
3. **Escribe el cálculo** en las celdas vacías y explica cada ecuación en las celdas de texto.
4. **Comprueba** que todo funcione con *Entorno de ejecución → Reiniciar y ejecutar todo*.
5. **Entrega en GitHub:** *Archivo → Guardar una copia en GitHub*, en tu rama `ejercicios/tu-usuario`, con la ruta `ejercicios/entregas/tu-usuario/paso_N.ipynb`. Ese es tu commit.
6. **Documenta:** agrega la sección del paso a tu `documento.md`, en formato de hoja dividida. Hay un modelo en [`ejercicios/entregas/_ejemplo`](../ejercicios/entregas/_ejemplo/documento.md).
7. **Abre el pull request.** La comprobación automática ejecuta tu cuaderno; tu líder técnica lo revisa y lo aprueba.

La guía completa, con capturas de cada paso, está en [Cómo aportar](../CONTRIBUTING.md).

---
## Paso 1 — Requisitos de la misión

**Objetivo:** Traducir los requisitos de LASC a números: el peso del cohete al despegar y el empuje mínimo que exige el reglamento.

**Viene de:** solo `mision.json`.

**Qué se obtiene:** tu cuaderno `paso_1.ipynb` y la sección del paso en tu `documento.md`.

<table>
<tr><th width="60%">Qué tienes que hacer</th><th width="40%">Pistas y comprobación</th></tr>
<tr>
<td valign="top">

#### 1. Lee la teoría

[Paso 1 en la guía](00_mision_comun.md#paso-1): ecuaciones, términos y suposiciones.

#### 2. Abre la plantilla

**[Abrir paso_1.ipynb en Colab](https://colab.research.google.com/github/ATLASX-ROCKETRY/motor-solido/blob/main/ejercicios/plantillas/paso_1.ipynb)**

#### 3. Tu cuaderno debe imprimir

| Resultado | Unidad | Qué es |
|---|---|---|
| `W0` | N | peso inicial del cohete |
| `F_reg` | N | empuje mínimo reglamentario |

</td>
<td valign="top">

#### Por dónde empezar

1. Escribe la ecuación del peso con la masa máxima y la gravedad de `mision.json`.
2. Con la relación empuje/peso mínima, calcula el empuje mínimo.

#### Para pensar

- El reglamento fija la relación con el mayor entre el empuje inicial y el medio. Si el empuje medio cumple 5 a 1 pero el inicial no, ¿qué le pasa al cohete en los primeros metros del riel y por qué eso importa para la estabilidad?
- Si el equipo baja la masa a 8 kg, ¿qué resultados de este paso cambian y cuáles no? Pruébalo cambiando el valor en tu copia de la misión, sin tocar `mision.json`.

</td>
</tr>
</table>

> **Resultado del paso 1:** tu cuaderno imprime `W0`, `F_reg` y la comprobación automática lo compara con la guía.
>
> **Con este resultado →** entrega el paso por pull request y sigue con el siguiente.

---
## Paso 2 — Velocidad al apagarse el motor

**Objetivo:** Estimar qué velocidad debe tener el cohete al apagarse el motor para subir hasta el apogeo, sin aire.

**Viene de:** solo `mision.json`.

**Qué se obtiene:** tu cuaderno `paso_2.ipynb` y la sección del paso en tu `documento.md`.

<table>
<tr><th width="60%">Qué tienes que hacer</th><th width="40%">Pistas y comprobación</th></tr>
<tr>
<td valign="top">

#### 1. Lee la teoría

[Paso 2 en la guía](00_mision_comun.md#paso-2): ecuaciones, términos y suposiciones.

#### 2. Abre la plantilla

**[Abrir paso_2.ipynb en Colab](https://colab.research.google.com/github/ATLASX-ROCKETRY/motor-solido/blob/main/ejercicios/plantillas/paso_2.ipynb)**

#### 3. Tu cuaderno debe imprimir

| Resultado | Unidad | Qué es |
|---|---|---|
| `v_b` | m/s | velocidad al apagado |

</td>
<td valign="top">

#### Por dónde empezar

1. Plantea la conservación de la energía entre el apagado y el apogeo.
2. Despeja la velocidad y usa el apogeo de `mision.json`.

#### Para pensar

- Este valor ignora el aire y supone que el motor se apaga a ras del suelo. Analiza cada simplificación por separado: ¿cada una hace que la velocidad real necesaria sea mayor o menor?
- ¿Por qué la masa del cohete no aparece en el resultado? ¿En qué paso empieza a importar?

</td>
</tr>
</table>

> **Resultado del paso 2:** tu cuaderno imprime `v_b` y la comprobación automática lo compara con la guía.
>
> **Con este resultado →** entrega el paso por pull request y sigue con el siguiente.

---
## Paso 3 — Impulso estimado a mano

**Objetivo:** Estimar el impulso total incluyendo la pérdida por gravedad mientras el motor empuja, primero con masa constante y luego con masa media.

**Viene de:** `v_b` (paso 2).

**Qué se obtiene:** tu cuaderno `paso_3.ipynb` y la sección del paso en tu `documento.md`.

<table>
<tr><th width="60%">Qué tienes que hacer</th><th width="40%">Pistas y comprobación</th></tr>
<tr>
<td valign="top">

#### 1. Lee la teoría

[Paso 3 en la guía](00_mision_comun.md#paso-3): ecuaciones, términos y suposiciones.

#### 2. Abre la plantilla

**[Abrir paso_3.ipynb en Colab](https://colab.research.google.com/github/ATLASX-ROCKETRY/motor-solido/blob/main/ejercicios/plantillas/paso_3.ipynb)**

#### 3. Tu cuaderno debe imprimir

| Resultado | Unidad | Qué es |
|---|---|---|
| `I_masa_cte` | N·s | impulso con masa constante |
| `t_b` | s | tiempo de quemado con ese impulso |
| `I_masa_media` | N·s | impulso con la masa media durante el quemado |

</td>
<td valign="top">

#### Por dónde empezar

1. Escribe el balance de impulso: lo que entrega el motor es lo que gana el cohete más lo que pierde por gravedad.
2. Con el empuje medio de `mision.json`, despeja el impulso y el tiempo de quemado.
3. Repite con la masa media (la mitad del propelente ya quemado): necesitas la masa de propelente, que depende del impulso y del impulso específico.

#### Para pensar

- Calcula el impulso para un empuje medio de 1200 N y de 2400 N. ¿Por qué un motor con más empuje necesita menos impulso? ¿Tiene un límite esa ventaja?
- La masa media da un impulso menor que la masa constante. ¿Cuál de las dos estimaciones está más cerca del vuelo real y qué le falta a las dos?

</td>
</tr>
</table>

> **Resultado del paso 3:** tu cuaderno imprime `I_masa_cte`, `t_b`, `I_masa_media` y la comprobación automática lo compara con la guía.
>
> **Con este resultado →** entrega el paso por pull request y sigue con el siguiente.

---
## Paso 4 — Impulso requerido con vuelo simulado

**Objetivo:** Escribir una simulación del vuelo vertical con arrastre y masa variable, y buscar el impulso que lleva el cohete exactamente al apogeo.

**Viene de:** solo `mision.json`.

**Qué se obtiene:** tu cuaderno `paso_4.ipynb` y la sección del paso en tu `documento.md`.

<table>
<tr><th width="60%">Qué tienes que hacer</th><th width="40%">Pistas y comprobación</th></tr>
<tr>
<td valign="top">

#### 1. Lee la teoría

[Paso 4 en la guía](00_mision_comun.md#paso-4): ecuaciones, términos y suposiciones.

#### 2. Abre la plantilla

**[Abrir paso_4.ipynb en Colab](https://colab.research.google.com/github/ATLASX-ROCKETRY/motor-solido/blob/main/ejercicios/plantillas/paso_4.ipynb)**

#### 3. Tu cuaderno debe imprimir

| Resultado | Unidad | Qué es |
|---|---|---|
| `I_req` | N·s | impulso que da 1000 m de apogeo |
| `v_max` | m/s | velocidad máxima del vuelo |

</td>
<td valign="top">

#### Por dónde empezar

1. Escribe una función `apogeo(I)` que integre el vuelo paso a paso en el tiempo (por ejemplo con dt = 1 ms): empuje, peso y arrastre con densidad del aire que baja con la altura.
2. Durante el quemado la masa baja al ritmo del gasto de propelente; después queda constante.
3. Busca el impulso que da el apogeo objetivo, por ejemplo con el método de bisección entre 1000 y 3000 N·s.
4. Grafica la altura y la velocidad en el tiempo para revisar que el vuelo tenga sentido.

#### Para pensar

- ¿Cuánto impulso extra pide el aire frente al paso 3? Repite con Cd = 0.6 y con Cd = 0.4: ¿la relación es lineal?
- Reduce dt a la mitad. Si el resultado cambia más de 1 N·s, ¿qué te dice eso sobre tu integración?

</td>
</tr>
</table>

> **Resultado del paso 4:** tu cuaderno imprime `I_req`, `v_max` y la comprobación automática lo compara con la guía.
>
> **Con este resultado →** entrega el paso por pull request y sigue con el siguiente.

---
## Paso 5 — Margen de diseño y masa de propelente

**Objetivo:** Agregar el margen de diseño al impulso requerido y calcular la masa de propelente y el tiempo de quemado.

**Viene de:** `I_req` (paso 4).

**Qué se obtiene:** tu cuaderno `paso_5.ipynb` y la sección del paso en tu `documento.md`.

<table>
<tr><th width="60%">Qué tienes que hacer</th><th width="40%">Pistas y comprobación</th></tr>
<tr>
<td valign="top">

#### 1. Lee la teoría

[Paso 5 en la guía](00_mision_comun.md#paso-5): ecuaciones, términos y suposiciones.

#### 2. Abre la plantilla

**[Abrir paso_5.ipynb en Colab](https://colab.research.google.com/github/ATLASX-ROCKETRY/motor-solido/blob/main/ejercicios/plantillas/paso_5.ipynb)**

#### 3. Tu cuaderno debe imprimir

| Resultado | Unidad | Qué es |
|---|---|---|
| `I_dis` | N·s | impulso de diseño |
| `m_p` | kg | masa de propelente |
| `t_b` | s | tiempo de quemado de diseño |

</td>
<td valign="top">

#### Por dónde empezar

1. Aplica el margen de `mision.json` al impulso requerido.
2. Con el impulso específico y la gravedad estándar, calcula la masa de propelente.
3. Con el empuje medio, calcula el tiempo de quemado.

#### Para pensar

- El margen cubre incertidumbres. Nombra tres que vengan de pasos anteriores y estima, con números, cuál pesa más.
- Si el impulso específico real fuera 95 s en vez de 104 s, ¿cuánto propelente más haría falta? ¿Seguiría cabiendo en 10 kg?

</td>
</tr>
</table>

> **Resultado del paso 5:** tu cuaderno imprime `I_dis`, `m_p`, `t_b` y la comprobación automática lo compara con la guía.
>
> **Con este resultado →** entrega el paso por pull request y sigue con el siguiente.

---
## Paso 6 — Presupuesto de masa (parte común)

**Objetivo:** Repartir los 10 kg entre propelente, estructura del motor y resto del cohete, y hallar la fracción de propelente mínima.

**Viene de:** `m_p` (paso 5).

**Qué se obtiene:** tu cuaderno `paso_6.ipynb` y la sección del paso en tu `documento.md`.

<table>
<tr><th width="60%">Qué tienes que hacer</th><th width="40%">Pistas y comprobación</th></tr>
<tr>
<td valign="top">

#### 1. Lee la teoría

[Paso 6 en la guía](00_mision_comun.md#paso-6): ecuaciones, términos y suposiciones.

#### 2. Abre la plantilla

**[Abrir paso_6.ipynb en Colab](https://colab.research.google.com/github/ATLASX-ROCKETRY/motor-solido/blob/main/ejercicios/plantillas/paso_6.ipynb)**

#### 3. Tu cuaderno debe imprimir

| Resultado | Unidad | Qué es |
|---|---|---|
| `zeta_min` | — | fracción de propelente mínima |
| `m_estr_max` | kg | masa máxima de la estructura del motor |

</td>
<td valign="top">

#### Por dónde empezar

1. Escribe la suma de masas del cohete con la masa del resto de `mision.json`.
2. Despeja la masa máxima de la estructura y la fracción de propelente mínima.

#### Para pensar

- ¿Qué significa físicamente la fracción mínima? Explícalo sin fórmulas.
- Si la carga útil sube 0.5 kg, ¿cuánto sube la fracción mínima? Con los valores típicos de acero y de aluminio de los ejemplos, ¿cuál material deja de servir primero?

</td>
</tr>
</table>

> **Resultado del paso 6:** tu cuaderno imprime `zeta_min`, `m_estr_max` y la comprobación automática lo compara con la guía.
>
> **Con este resultado →** entrega el paso por pull request y sigue con el siguiente.

---
## Paso 7 — Volumen de propelente

**Objetivo:** Calcular el volumen que ocupa el propelente, que es el dato de partida de la geometría del grano.

**Viene de:** `m_p` (paso 5).

**Qué se obtiene:** tu cuaderno `paso_7.ipynb` y la sección del paso en tu `documento.md`.

<table>
<tr><th width="60%">Qué tienes que hacer</th><th width="40%">Pistas y comprobación</th></tr>
<tr>
<td valign="top">

#### 1. Lee la teoría

[Paso 7 en la guía](00_mision_comun.md#paso-7): ecuaciones, términos y suposiciones.

#### 2. Abre la plantilla

**[Abrir paso_7.ipynb en Colab](https://colab.research.google.com/github/ATLASX-ROCKETRY/motor-solido/blob/main/ejercicios/plantillas/paso_7.ipynb)**

#### 3. Tu cuaderno debe imprimir

| Resultado | Unidad | Qué es |
|---|---|---|
| `V_p` | cm³ | volumen de propelente |

</td>
<td valign="top">

#### Por dónde empezar

1. Calcula la densidad real del grano colado con la densidad teórica y la fracción de `mision.json`.
2. Divide la masa entre la densidad y convierte a cm³.

#### Para pensar

- La densidad real es el 95 % de la teórica. ¿De dónde viene ese 5 % y cómo lo medirías en el taller con una balanza y un calibrador?
- Si el grano sale al 90 %, ¿qué cambia: el volumen, la masa o las dos? ¿Qué harías para seguir teniendo el mismo impulso?

</td>
</tr>
</table>

> **Resultado del paso 7:** tu cuaderno imprime `V_p` y la comprobación automática lo compara con la guía.
>
> **Con este resultado →** entrega el paso por pull request y sigue con el siguiente.

---
## Pasos 8 a 11 — Geometría del grano BATES

**Objetivo:** Dimensionar el grano BATES: alma, diámetros, largo neutro de cada segmento y número de segmentos, para tu variante.

**Viene de:** `V_p` (paso 7), `t_b` (paso 5).

**Qué se obtiene:** tu cuaderno `paso_8_11.ipynb` y la sección del paso en tu `documento.md`.

<table>
<tr><th width="60%">Qué tienes que hacer</th><th width="40%">Pistas y comprobación</th></tr>
<tr>
<td valign="top">

#### 1. Lee la teoría

[Pasos 8 a 11 en la guía](ejemplo_1_bates_acero304.md#pasos-8-a-11): ecuaciones, términos y suposiciones.

#### 2. Abre la plantilla

**[Abrir paso_8_11.ipynb en Colab](https://colab.research.google.com/github/ATLASX-ROCKETRY/motor-solido/blob/main/ejercicios/plantillas/paso_8_11.ipynb)**

#### 3. Tu cuaderno debe imprimir

| Resultado | Unidad | Qué es |
|---|---|---|
| `N` | — | número de segmentos |
| `D` | mm | diámetro exterior del grano |
| `d0` | mm | diámetro inicial del núcleo |
| `L0` | mm | largo de cada segmento |

</td>
<td valign="top">

#### Por dónde empezar

1. Con la velocidad de regresión de `mision.json` y el tiempo de quemado, calcula el alma.
2. Relaciona el alma con el diámetro exterior y el del núcleo, y usa la condición de largo neutro.
3. Calcula el volumen de un segmento y el número de segmentos. Revisa que el tubo resultante quepa en el fuselaje.
4. Variante E3: fija N = 4 y recalcula. Anota qué criterio cambia.

#### Para pensar

- El alma no depende del material de la carcasa ni del número de segmentos. ¿Por qué? ¿Qué sí depende del número de segmentos?
- Con menos segmentos cada uno es más largo. ¿Qué le pasa al diámetro y al tubo? ¿Sigue sirviendo el tubo comercial de 76.2 mm?

</td>
</tr>
</table>

> **Resultado del pasos 8 a 11:** tu cuaderno imprime `N`, `D`, `d0`, `L0` y la comprobación automática lo compara con la guía.
>
> **Con este resultado →** entrega el paso por pull request y sigue con el siguiente.

---
## Pasos F1 a F3 — Geometría del grano Finocyl

**Objetivo:** Diseñar un Finocyl para el tubo de aluminio: elegir núcleo, número y tamaño de aletas, y el largo, con los criterios del ejemplo 3.

**Viene de:** `V_p` (paso 7), `t_b` (paso 5).

**Qué se obtiene:** tu cuaderno `paso_F.ipynb` y la sección del paso en tu `documento.md`.

<table>
<tr><th width="60%">Qué tienes que hacer</th><th width="40%">Pistas y comprobación</th></tr>
<tr>
<td valign="top">

#### 1. Lee la teoría

[Pasos F1 a F3 en la guía](ejemplo_3_finocyl_acero304.md#paso-f1): ecuaciones, términos y suposiciones.

#### 2. Abre la plantilla

**[Abrir paso_F.ipynb en Colab](https://colab.research.google.com/github/ATLASX-ROCKETRY/motor-solido/blob/main/ejercicios/plantillas/paso_F.ipynb)**

#### 3. Tu cuaderno debe imprimir

| Resultado | Unidad | Qué es |
|---|---|---|
| `D` | mm | diámetro exterior del grano |
| `L` | mm | largo del grano |
| `t95` | s | tiempo en quemar el 95 % del propelente |
| `G` | kg/(m²·s) | flujo másico máximo por el puerto |
| `variacion_Ab` | % | variación del área de quemado entre 0 y 90 % |

</td>
<td valign="top">

#### Por dónde empezar

1. El diámetro del grano lo fija el tubo de aluminio y el espesor de liner que elijas. Justifica el liner.
2. Puedes usar `traer_script('finocyl_geom.py')` y luego `import finocyl_geom` para calcular el área de quemado, o escribir tu propio método.
3. Haz una búsqueda sobre núcleo, aletas y largo. Criterios: 95 % quemado en el tiempo de diseño ± 5 %, G ≤ 1400 kg/(m²·s) y la menor variación de área.
4. Grafica el área de quemado contra el espesor quemado para tu elección.

#### Para pensar

- ¿Por qué las aletas hacen el empuje más neutro? ¿Qué pasa con el flujo másico en el puerto si agregas aletas?
- Con aluminio el liner puede ser más fino. ¿Lo aprovechas para un grano más grande o para más margen térmico? Justifica con números.

</td>
</tr>
</table>

> **Resultado del pasos f1 a f3:** tu cuaderno imprime `D`, `L`, `t95`, `G`, `variacion_Ab` y la comprobación automática lo compara con la guía.
>
> **Con este resultado →** entrega el paso por pull request y sigue con el siguiente.

---
## Paso 12 — Dimensiones del tubo del motor

**Objetivo:** Calcular el diámetro interior y el largo del tubo con el grano, la holgura y el liner, y elegir un tubo comercial.

**Viene de:** `D` (paso 8_11), `L0` (paso 8_11), `N` (paso 8_11).

**Qué se obtiene:** tu cuaderno `paso_12.ipynb` y la sección del paso en tu `documento.md`.

<table>
<tr><th width="60%">Qué tienes que hacer</th><th width="40%">Pistas y comprobación</th></tr>
<tr>
<td valign="top">

#### 1. Lee la teoría

[Paso 12 en la guía](ejemplo_1_bates_acero304.md#paso-12): ecuaciones, términos y suposiciones.

#### 2. Abre la plantilla

**[Abrir paso_12.ipynb en Colab](https://colab.research.google.com/github/ATLASX-ROCKETRY/motor-solido/blob/main/ejercicios/plantillas/paso_12.ipynb)**

#### 3. Tu cuaderno debe imprimir

| Resultado | Unidad | Qué es |
|---|---|---|
| `D_int_tubo` | mm | diámetro interior del tubo |
| `L_tubo` | mm | largo del tubo |

</td>
<td valign="top">

#### Por dónde empezar

1. Suma al diámetro del grano la holgura por lado y el liner por lado.
2. Suma los largos: segmentos, separaciones, tapa y espacio de la tobera.
3. Busca un tubo comercial que cumpla y revisa que quepa en el fuselaje.

#### Para pensar

- ¿Qué decide el espesor del liner: la protección térmica o el espacio que queda entre el grano y el tubo comercial? Justifícalo con tus números.
- Si el tubo comercial que encuentras es 1 mm más ancho por dentro de lo que necesitas, ¿qué opciones tienes y cuál eliges?

</td>
</tr>
</table>

> **Resultado del paso 12:** tu cuaderno imprime `D_int_tubo`, `L_tubo` y la comprobación automática lo compara con la guía.
>
> **Con este resultado →** entrega el paso por pull request y sigue con el siguiente.

---

## Cómo se revisa

La comprobación automática (`ejercicios/comprobar.py`) ejecuta cada cuaderno de principio a fin y compara lo que imprime con la guía:

| Estado | Qué significa | ¿Bloquea el pull request? |
|---|---|---|
| **OK** | Coincide con la guía dentro de la tolerancia | No |
| **REVISAR** | No coincide. Puede ser un error o una suposición tuya distinta: explícala en tu documento | No: lo conversas con la revisora |
| **FALTA** | El cuaderno no imprime un resultado obligatorio | Sí |
| **ERROR** | El cuaderno no se pudo ejecutar de arriba abajo | Sí |
| **SIN REFERENCIA** | No hay valor de la guía: es un diseño nuevo o la misión cambió | No |

Coincidir con la guía no es la meta: la meta es **entender por qué** sale ese número. Un REVISAR bien explicado vale más que un OK copiado.
