# Modelo de cámara — pasos 13 a 16

Este documento toma los granos de los ejemplos y calcula lo que pasa **dentro del motor**: la presión de la cámara, el tamaño de la garganta de la tobera y la curva de empuje. Se aplica a los dos granos diseñados: el **BATES** de los ejemplos 1 y 2 (es el mismo grano) y el **Finocyl** del ejemplo 3.

Cálculo: `python3 scripts/camara.py`. Los pasos 13 y 14 son fórmulas escritas; el paso 15 es una **simulación** (se indica en cada valor) y el paso 16 usa sus resultados.

**Versión web:** https://atlasx-rocketry.github.io/motor-solido/ejemplos/modelo_camara.html

## Cómo leer este documento

Cada paso es una hoja dividida en dos columnas:

- **Resolución** (izquierda): qué se calcula, con qué ecuación, qué significa cada término y el resultado.
- **Suposición y análisis** (derecha): qué se supone en esa fila, por qué se acepta y cuánto cambia el resultado si no se cumple. Solo usa lo calculado hasta ese paso.

Al final de cada paso se indica el **resultado** y qué permite calcular en el **paso siguiente**.

**Secuencia:** Datos de entrada → Paso 13 (propiedades de la combustión) → Paso 14 (presión de equilibrio y garganta) → Paso 15 (presión en el tiempo) → Paso 16 (empuje y salida del riel) → Resumen para la carcasa

---

## Datos de entrada — De la misión común y de los ejemplos

**Pregunta:** ¿qué datos llegan de los documentos anteriores?

**Qué se obtiene:** lo que necesita el modelo de cámara de cada grano.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### De la misión común

| Símbolo | Nombre | Valor | Paso de origen |
|---|---|---|---|
| $\bar F$ | Empuje medio | 1600 N | 3 |
| $I_{dis}$ | Impulso de diseño | 1828 N·s | 5 |
| $t_{b,dis}$ | Tiempo de combustión de diseño | 1.14 s | 5 |
| $m_p$ | Masa de propelente | 1.792 kg | 5 |
| $\dot m$ | Gasto de propelente, $m_p/t_b$ | 1.569 kg/s | 5 |
| $I_{sp}$ | Impulso específico | 104 s | Propelente |
| $\rho_p$ | Densidad del grano | 1749 kg/m³ | Propelente |

#### De los ejemplos

| Magnitud | BATES (ejemplos 1 y 2) | Finocyl (ejemplo 3) |
|---|---|---|
| Diámetro del grano | 67.35 mm | 67.35 mm |
| Largo de propelente | 637 mm | 540 mm |
| Área de quemado media | 115 703 mm² | 113 786 mm² |
| Alma | 8.86 mm | 8.68 mm en la punta de la aleta |

</td>
<td valign="top">

#### SD.1 · Un modelo para dos granos

**Qué se supone.** Que basta con dos cálculos: los ejemplos 1 y 2 tienen el mismo grano y solo cambia el material de la carcasa, que no influye en la presión.

**Por qué se acepta.** La presión depende del gas que produce el grano y del que sale por la garganta, no del material del tubo.

**Área media.** Es el promedio del área de quemado entre 0 y 90 % del propelente quemado, calculado con las curvas de cada ejemplo.

</td>
</tr>
</table>

> **Resultado:** gasto de 1.569 kg/s y las curvas de área de quemado de los dos granos.
>
> **Con este resultado →** el paso 13 define las propiedades del gas de la combustión.

---

## Paso 13 — Propiedades de la combustión

**Pregunta:** ¿qué propiedades del gas caliente necesita el modelo, y de dónde salen?

**Viene de:** el modelo termoquímico previo del KNSB, el mismo que dio $I_{sp}$ = 104 s (misión común, propelente).

**Qué se obtiene:** $c^*$, $\gamma$, la temperatura, la constante del gas y el coeficiente de empuje.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Variables

| Símbolo | Nombre | Valor | Unidad |
|---|---|---|---|
| $c^*$ | Velocidad característica | 893 | m/s |
| $\gamma$ | Relación de calores específicos del gas con partículas | 1.135 | — |
| $T_c$ | Temperatura de llama en la cámara | 1634 | K |
| $R$ | Constante del gas | 197.2 (calculado) | J/(kg·K) |
| $C_F$ | Coeficiente de empuje | 1.142 (calculado) | — |

#### 2. Qué es la velocidad característica

Dice cuánta presión sostiene el gas por cada kg/s que pasa por la garganta. Depende solo del propelente, no de la tobera:

$$c^* = \frac{P\,A_t}{\dot m}$$

- $P$: presión de cámara.
- $A_t$: área de la garganta de la tobera (el punto más angosto).
- $\dot m$: gasto de gas que sale.

#### 3. Constante del gas

Se despeja de la relación entre $c^*$, $\gamma$ y $T_c$:

$$c^* = \frac{\sqrt{R\,T_c}}{\Gamma}, \qquad \Gamma = \sqrt{\gamma}\left(\frac{2}{\gamma+1}\right)^{\frac{\gamma+1}{2(\gamma-1)}} = 0.6356$$

$$R = \frac{(c^*\,\Gamma)^2}{T_c} = \frac{(893 \times 0.6356)^2}{1634} = 197.2\ \text{J/(kg·K)}$$

Equivale a una masa molar de $8314/197.2 = 42.2$ kg/kmol.

#### 4. Coeficiente de empuje

El empuje es $F = C_F\,P\,A_t$. Para que el motor entregue el $I_{sp}$ de la misión común:

$$C_F = \frac{I_{sp}\,g_0}{c^*} = \frac{104 \times 9.80665}{893} = 1.142$$

</td>
<td valign="top">

#### S13.1 · Valores provisionales

**Qué se supone.** $c^*$ = 893 m/s, $\gamma$ = 1.135 y $T_c$ = 1634 K, del modelo termoquímico del motor de 38 mm de los apuntes.

**Por qué se acepta.** Son coherentes con el $I_{sp}$ = 104 s usado en toda la cadena.

**Qué falta.** Confirmarlos con un cálculo de equilibrio químico (por ejemplo, NASA CEA o ProPEP) para el KNSB del equipo y con una prueba estática.

> Están marcados como provisionales, igual que el $I_{sp}$.

#### S13.2 · Gas con partículas

**Qué se supone.** $\gamma$ = 1.135 es el valor de la mezcla de gas y partículas sólidas (sales de potasio). Las partículas llevan calor pero no aportan presión, por eso $\gamma$ es más bajo que el de un gas solo.

#### S13.3 · $C_F$ constante

**Qué se supone.** Un solo $C_F$ para toda la combustión.

**Qué pasa en realidad.** $C_F$ depende de la presión y de la forma de la tobera, que todavía no está diseñada. Se toma el valor que reproduce $I_{sp}$ = 104 s.

</td>
</tr>
</table>

> **Resultado del paso 13:** $c^*$ = 893 m/s, $\gamma$ = 1.135, $T_c$ = 1634 K, $R$ = 197.2 J/(kg·K) y $C_F$ = 1.142.
>
> **Con este resultado →** el paso 14 calcula la presión de equilibrio y el tamaño de la garganta.

---

## Paso 14 — Presión de equilibrio y garganta

**Pregunta:** ¿qué tamaño de garganta hace que el motor trabaje a 2.5 MPa, en el centro de la meseta del KNSB?

**Viene de:** $c^*$ (paso 13), el área media de quemado (datos de entrada) y la ley de Vieille (misión común, propelente).

**Qué se obtiene:** el diámetro de la garganta, la relación $K_n$ y qué tan sensible es la presión.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Idea física: lo que entra es igual a lo que sale

Cuando el motor ya encendió, la presión se estabiliza en el valor en que el gas que **produce** el grano es igual al gas que **sale** por la garganta:

$$\underbrace{\rho_p\,r\,A_b}_{\text{gas que produce el grano}} = \underbrace{\frac{P\,A_t}{c^*}}_{\text{gas que sale}}$$

- $\rho_p\,r\,A_b$: densidad del propelente × velocidad de regresión × área que quema.
- $P\,A_t/c^*$: definición de $c^*$ (paso 13), despejando el gasto.

#### 2. Presión de equilibrio

Con la ley de Vieille, $r = a\,P^n$, y llamando $K_n = A_b/A_t$:

$$\rho_p\,a\,P^n\,A_b = \frac{P\,A_t}{c^*} \quad\Longrightarrow\quad \boxed{P = \left(\rho_p\,a\,c^*\,K_n\right)^{\frac{1}{1-n}}}$$

- $K_n$: cuántas veces es más grande el área que quema que el área de la garganta.
- En la meseta, $n$ = −0.013 ≈ 0: la presión es casi **proporcional** a $K_n$.

#### 3. Garganta para 2.5 MPa

Se despeja el área de la garganta con la presión de diseño:

$$A_t = \frac{\rho_p\,r\,\bar A_b\,c^*}{P} = \frac{\dot m\,c^*}{P}$$

| | BATES | Finocyl |
|---|---|---|
| $\bar A_b$ | 115 703 mm² | 113 786 mm² |
| $A_t$ | 560.8 mm² | 551.5 mm² |
| **Diámetro de garganta $d_t$** | **26.7 mm** | **26.5 mm** |
| $K_n$ | 206 | 206 |

Cálculo para el BATES: $A_t = 1749 \times 0.00776 \times 0.1157 \times 893 / (2.5 \times 10^6) = 5.61 \times 10^{-4}$ m², y $d_t = \sqrt{4A_t/\pi}$ = 26.7 mm.

</td>
<td valign="top">

#### S14.1 · Por qué 2.5 MPa

**Qué se elige.** El centro de la meseta del KNSB (1.5 a 3.8 MPa).

**Por qué.** Deja margen hacia los dos lados: si la presión real sale distinta, sigue dentro de la meseta, donde la velocidad de regresión casi no cambia.

#### S14.2 · Sensibilidad de la presión

Con la fórmula del paso 14 se repite el cálculo cambiando un dato a la vez:

| Cambio | Presión |
|---|---|
| Garganta 0.2 mm más chica | 2.54 MPa |
| **Caso de diseño** | **2.50 MPa** |
| Garganta 0.2 mm más grande | 2.47 MPa |
| Velocidad de regresión +10 % | 2.75 MPa |
| $c^*$ +5 % | 2.62 MPa |
| Las dos anteriores juntas | 2.88 MPa |

> En todos los casos la presión queda dentro de la meseta, por debajo de 3.8 MPa.

**Qué pasa si la supera.** Por encima de 3.8 MPa el exponente $n$ sube a 0.535: la presión se vuelve mucho más sensible y la combustión, más rápida.

</td>
</tr>
</table>

> **Resultado del paso 14:** garganta de **26.7 mm** (BATES) y **26.5 mm** (Finocyl), con $K_n$ ≈ 206 y presión de equilibrio de 2.5 MPa.
>
> **Con este resultado →** el paso 15 calcula cómo cambia la presión durante toda la combustión, desde el encendido hasta el apagado.

---

## Paso 15 — Presión en el tiempo (volumen de control)

**Pregunta:** ¿cómo sube, se mantiene y baja la presión desde el encendido hasta que se acaba el propelente?

**Viene de:** la garganta (paso 14), las propiedades del gas (paso 13) y las curvas de área de quemado de los ejemplos.

**Qué se obtiene:** la curva de presión, la presión máxima y la duración de la combustión.

**Valores simulados en este paso.** Las ecuaciones no se resuelven a mano. Las resuelve `scripts/camara.py`, un programa en Python escrito por Claude (asistente de IA), con el método de Euler en pasos de 10 µs. Se ejecuta con `python3 scripts/camara.py`. Todo valor marcado **(simulado)** sale de ese programa.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. El volumen de control

Es el espacio lleno de gas dentro del motor: el núcleo, los espacios entre segmentos y los extremos. En él se cuenta la masa de gas: **lo que se acumula es lo que entra menos lo que sale**.

- **Entra:** gas del propelente que quema, $\rho_p\,r\,A_b$.
- **Sale:** gas por la garganta, $\dot m_{out}$.
- **El volumen crece:** al quemarse, el propelente deja espacio libre, $dV/dt = A_b\,r$.

#### 2. Ecuaciones

Balance de masa con el gas ideal ($P = \rho_{gas} R T_c$):

$$V\,\frac{dP}{dt} = R\,T_c\left(\rho_p\,r\,A_b - \dot m_{out}\right) - P\,A_b\,r$$

- $V\,dP/dt$: cómo sube o baja la presión en el volumen libre.
- $R\,T_c(\dots)$: el gas que se acumula, convertido en presión.
- $-P\,A_b\,r$: la presión que "se diluye" porque el volumen crece.

Regresión del grano y gasto por la garganta:

$$\frac{dx}{dt} = r = a\,P^n \qquad \dot m_{out} = \frac{P\,A_t}{c^*}$$

El gasto de la garganta vale así mientras el flujo es sónico, es decir, mientras $P/P_{atm} > 1.73$. Por debajo, el programa usa la fórmula de flujo subsónico.

#### 3. Cómo se resuelve

1. Se empieza con $P = P_{atm}$ y $x$ = 0, el instante del encendido.
2. En cada paso de 10 µs se calculan $r$, $A_b(x)$, el volumen libre y los dos gastos.
3. Con la ecuación se obtiene la nueva presión, y con $r$ el nuevo espesor quemado.
4. Se termina cuando se acabó el propelente y la presión volvió a la atmosférica.

</td>
<td valign="top">

#### S15.1 · Cámara a temperatura constante

**Qué se supone.** El gas está siempre a la temperatura de llama, 1634 K.

**Por qué se acepta.** El gas nuevo entra a esa temperatura y se renueva cada pocos milisegundos (S15.4). El balance de energía completo cambiaría sobre todo el arranque y la cola.

#### S15.2 · Encendido instantáneo

**Qué se supone.** Toda la superficie se enciende a la vez, en $t$ = 0.

**Qué pasa en realidad.** El encendedor tarda algunos milisegundos en encender todo el grano. La subida real de presión será algo más lenta.

#### S15.3 · Sin combustión erosiva

**Qué se supone.** La velocidad de regresión solo depende de la presión.

**Por qué se acepta.** El flujo másico es de 816 kg/m²s (BATES) y 944 kg/m²s (Finocyl), por debajo del límite práctico de 1400.

#### S15.4 · Qué tan rápido reacciona la cámara

El gas tarda en renovarse $\tau = V\,c^*/(R\,T_c\,A_t)$ ≈ **7 ms** (BATES). Como la combustión dura 1.14 s, la presión sigue casi al instante a los cambios del área de quemado.

</td>
</tr>
<tr>
<td valign="top">

#### 4. Resultados (simulado)

| Magnitud | BATES | Finocyl |
|---|---|---|
| Volumen libre al encender | 1351 cm³ | 1001 cm³ |
| Tiempo para llegar al 90 % de 2.5 MPa | 16 ms | 12 ms |
| **Presión máxima** | **2.50 MPa** | **2.55 MPa** |
| Cuándo ocurre | 0.58 s | 1.09 s |
| Presión media (con $P$ > 1.5 MPa) | 2.48 MPa | 2.48 MPa |
| Tiempo con $P$ > 1.5 MPa | 1.14 s | 1.13 s |
| Duración total, hasta $P_{atm}$ | 1.18 s | 1.39 s |

#### 5. Curva de presión (simulado)

| $t$ | BATES | Finocyl |
|---|---|---|
| 0.01 s | 1.90 MPa | 2.15 MPa |
| 0.02 s | 2.34 MPa | 2.45 MPa |
| 0.05 s | 2.47 MPa | 2.50 MPa |
| 0.20 s | 2.49 MPa | 2.49 MPa |
| 0.50 s | 2.50 MPa | 2.48 MPa |
| 0.80 s | 2.50 MPa | 2.47 MPa |
| 1.00 s | 2.48 MPa | 2.52 MPa |
| 1.10 s | 2.47 MPa | 2.53 MPa |
| 1.15 s | 1.35 MPa | 1.21 MPa |
| 1.20 s | 0.10 MPa | 0.76 MPa |
| 1.30 s | 0.10 MPa | 0.11 MPa |

</td>
<td valign="top">

#### Qué muestra la curva

- **Los dos granos se quedan en la meseta:** la presión va de 2.47 a 2.55 MPa durante toda la combustión principal.
- **El BATES es casi plano:** su máximo está a la mitad (0.58 s), donde su área de quemado es mayor (ejemplo 1, paso 11).
- **El Finocyl sube al final:** su máximo está a 1.09 s, cuando el área llega a su valor más alto (ejemplo 3, paso F3). Después viene la cola, que dura unos 0.2 s más.

#### S15.5 · Comprobaciones del cálculo (simulado)

| Prueba | Resultado |
|---|---|
| Paso de tiempo de 5 µs en vez de 10 µs | Presión máxima igual: 2.504 y 2.553 MPa |
| Velocidad de regresión +10 % | 2.75 y 2.80 MPa; el paso 14 predecía 2.75 MPa |
| $c^*$ +5 % | 2.63 y 2.68 MPa; el paso 14 predecía 2.62 MPa |

> La simulación coincide con la fórmula del paso 14 y no depende del paso de tiempo.

</td>
</tr>
</table>

> **Resultado del paso 15 (simulado):** presión máxima de **2.50 MPa** (BATES) y **2.55 MPa** (Finocyl), dentro de la meseta. La combustión principal dura 1.14 s en los dos.
>
> **Con este resultado →** el paso 16 convierte la presión en empuje y revisa la salida del riel con la curva real.

---

## Paso 16 — Empuje y salida del riel

**Pregunta:** ¿el empuje real, con su arranque y su cola, cumple la salida del riel a 30 m/s y entrega el impulso de la misión?

**Viene de:** la curva de presión (paso 15) y $C_F$ (paso 13).

**Qué se obtiene:** la curva de empuje, el impulso total y la velocidad de salida del riel.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Empuje

$$F = C_F\,P\,A_t$$

Con la presión de diseño, para el BATES: $F = 1.142 \times 2.5 \times 10^6 \times 5.599 \times 10^{-4} \approx 1598$ N.

#### 2. Resultados (simulado)

| Magnitud | BATES | Finocyl |
|---|---|---|
| Empuje máximo | 1601 N | 1608 N |
| Empuje medio (con $P$ > 1.5 MPa) | 1588 N | 1559 N |
| **Impulso total** | **1828 N·s** | **1827 N·s** |
| **Velocidad al salir del riel** | **31.2 m/s** | **31.0 m/s** |
| Tiempo en el riel | 0.21 s | 0.21 s |

- **Impulso:** los dos entregan los 1828 N·s de diseño (misión común, paso 5).
- **Riel:** con la curva real, que incluye el arranque, los dos salen a más de 30 m/s (LASC, FLT 4.3.4).

#### 3. Cómo se calcula la salida del riel

Se integra el movimiento del cohete en el riel con el empuje de cada instante y la masa que baja al quemar:

$$m(t)\,\frac{dv}{dt} = F(t) - m(t)\,g$$

hasta recorrer los 3.2 m guiados (misión común, paso 3).

</td>
<td valign="top">

#### S16.1 · El arranque cuesta poco

**Qué se revisa.** En el paso 3 de la misión común se supuso empuje constante desde el primer instante. La curva real tarda unos 20 ms en llegar al empuje pleno.

**Qué resulta.** Con empuje constante se obtenían 31.0 m/s. Con la curva real salen **31.2 m/s** (BATES) y **31.0 m/s** (Finocyl): el arranque cuesta muy poco, y lo compensa que el cohete pierde masa al quemar.

#### S16.2 · Con velocidad de regresión +10 %

El motor quema más rápido (1.04 s en vez de 1.14 s) con más empuje. El impulso es el mismo y la salida del riel mejora: es el lado seguro.

#### S16.3 · Vuelo en vertical dentro del riel

Se supone el riel vertical. A 80° de elevación la componente del peso a lo largo del riel es $g\,\sin 80°$, un 1.5 % menor: la salida mejora un poco.

</td>
</tr>
</table>

> **Resultado del paso 16 (simulado):** empuje de ~1590 N, impulso de **1828 N·s** y salida del riel a **31 m/s** en los dos granos.
>
> **Con este resultado →** queda la presión máxima que debe resistir la carcasa.

---

## Resumen para la carcasa

Lo que la etapa de carcasa necesita de este documento:

| Magnitud | BATES (ejemplos 1 y 2) | Finocyl (ejemplo 3) | Origen |
|---|---|---|---|
| Diámetro de garganta | 26.7 mm | 26.5 mm | Paso 14 |
| $K_n$ | 206 | 206 | Paso 14 |
| **Presión máxima de operación** | **2.50 MPa** | **2.55 MPa** | Paso 15 (simulado) |
| Presión máxima con regresión +10 % y $c^*$ +5 % | 2.88 MPa | 2.94 MPa | Paso 14, fórmula sobre la presión máxima |
| Empuje máximo | 1601 N | 1608 N | Paso 16 (simulado) |
| Impulso total | 1828 N·s | 1827 N·s | Paso 16 (simulado) |
| Salida del riel | 31.2 m/s | 31.0 m/s | Paso 16 (simulado) |

**Qué sigue:** con la presión máxima y un factor de seguridad de 1.5 a 2, calcular el espesor de pared del tubo de acero (ejemplos 1 y 3) y de aluminio (ejemplo 2). De ahí sale la masa real de la carcasa, que confirma o corrige la fracción de propelente $\zeta$ supuesta en cada ejemplo.

**Pendiente de este modelo:**

1. Confirmar $c^*$, $\gamma$ y $T_c$ con un cálculo de equilibrio químico y una prueba estática (S13.1).
2. Diseñar la tobera (ángulos y relación de expansión), que define el $C_F$ real (S13.3).
3. Modelar el encendedor y la combustión erosiva si las pruebas lo muestran necesario (S15.2 y S15.3).
