# Ejercicio E1 — Ejemplo resuelto del formato de entrega

Esta carpeta muestra **cómo se ve una entrega**. Solo resuelve el paso 1, que es el más corto, para que sirva de modelo. Tu entrega va en `ejercicios/entregas/tu-usuario/`, con los mismos archivos: `variante.txt`, un cuaderno `paso_N.ipynb` por paso y este `documento.md`.

**Columnas:** Resolución | Suposición y análisis

## Cómo leer este documento

- **Resolución** (izquierda): qué se calcula, con qué ecuación, qué significa cada término y el resultado.
- **Suposición y análisis** (derecha): qué se supone, por qué se acepta y cuánto cambia el resultado si no se cumple.

**Secuencia:** Paso 1 (requisitos)

---

## Paso 1 — Requisitos de la misión

**Pregunta:** ¿cuánto pesa el cohete al despegar y cuánto empuje mínimo exige LASC?

**Viene de:** `ejercicios/mision.json` (masa máxima de 10 kg y relación empuje/peso de 5 a 1).

**Qué se obtiene:** el peso inicial y el empuje mínimo reglamentario. Cálculo: `paso_1.ipynb`.

<table>
<tr><th width="60%">Resolución</th><th width="40%">Suposición y análisis</th></tr>
<tr>
<td valign="top">

#### 1. Peso inicial

$$W_0 = m_0\,g = 10 \times 9.81 = 98.1\ \text{N}$$

- $m_0$: masa máxima al despegue, con motor cargado y carga útil.
- $g$: aceleración de la gravedad, 9.81 m/s².

#### 2. Empuje mínimo

$$F_{reg} \ge (F/W)_{min}\,W_0 = 5 \times 98.1 = 490.5\ \text{N}$$

</td>
<td valign="top">

#### S1.1 · Masa máxima en el despegue

**Qué se supone.** El cohete despega con la masa máxima permitida, 10 kg.

**Por qué se acepta.** Es el caso más exigente: con menos masa, el mismo empuje da una relación mayor.

**Para pensar.** Si el empuje medio cumple 5 a 1 pero el inicial no, el cohete acelera poco en los primeros metros del riel y sale más lento, con menos estabilidad aerodinámica. Por eso el reglamento toma el mayor de los dos.

</td>
</tr>
</table>

> **Resultado del paso 1:** $W_0$ = **98.1 N** y empuje mínimo de **490.5 N**.
>
> **Con este resultado →** el paso 2 calcula la velocidad necesaria al apagarse el motor.
