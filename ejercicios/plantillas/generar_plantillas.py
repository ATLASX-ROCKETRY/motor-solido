"""Genera las plantillas de Colab de los ejercicios (paso_N.ipynb).

Uso:  python3 ejercicios/plantillas/generar_plantillas.py

Cada plantilla trae la tarea, el enlace a la teoría, la carga de mision.json y
celdas vacías. No trae la solución: el cálculo lo escribe cada estudiante.
"""
import json
import os

SITIO = "https://atlasx-rocketry.github.io/motor-solido/ejemplos/"
REPO_RAW = "https://raw.githubusercontent.com/ATLASX-ROCKETRY/motor-solido/main/"
AQUI = os.path.dirname(os.path.abspath(__file__))

PREPARAR = '''# Preparación: lee la misión y define cómo imprimir resultados. No hace falta cambiar esta celda.
import json, math, os, sys, urllib.request

REPO_RAW = "%s"

def cargar_mision():
    """Lee ejercicios/mision.json: del repositorio si está, o de GitHub si estás en Colab."""
    for ruta in ["mision.json", "../mision.json", "../../mision.json", "ejercicios/mision.json"]:
        if os.path.exists(ruta):
            return json.load(open(ruta, encoding="utf-8"))
    return json.load(urllib.request.urlopen(REPO_RAW + "ejercicios/mision.json"))

def traer_script(nombre):
    """Deja disponible un script de la guía (carpeta scripts/) para importarlo."""
    for ruta in ["../../../scripts", "scripts"]:
        if os.path.exists(os.path.join(ruta, nombre)):
            sys.path.insert(0, os.path.abspath(ruta)); return
    urllib.request.urlretrieve(REPO_RAW + "scripts/" + nombre, nombre)

def resultado(clave, valor, unidad=""):
    """Imprime un resultado con el formato que lee la comprobación automática."""
    if valor is None:
        raise ValueError(f"Falta calcular {clave}: reemplaza el None por tu cálculo.")
    print(f"RESULTADO {clave} = {valor:.6g} {unidad}")

M = cargar_mision()
print("Misión cargada:", {k: v for k, v in M.items() if not k.startswith("_") and not isinstance(v, list)})''' % REPO_RAW

PASOS = {
    "1": dict(titulo="Paso 1 · Requisitos de la misión", teoria="mision_comun.html#paso-1",
              objetivo="Traducir los requisitos de LASC a números: el peso del cohete al despegar y el empuje mínimo que exige el reglamento.",
              salidas=[("W0", "N", "peso inicial del cohete"), ("F_reg", "N", "empuje mínimo reglamentario")],
              previos=[],
              guia=["Escribe la ecuación del peso con la masa máxima y la gravedad de `mision.json`.",
                    "Con la relación empuje/peso mínima, calcula el empuje mínimo."],
              preguntas=["El reglamento fija la relación con el mayor entre el empuje inicial y el medio. Si el empuje medio cumple 5 a 1 pero el inicial no, ¿qué le pasa al cohete en los primeros metros del riel y por qué eso importa para la estabilidad?",
                         "Si el equipo baja la masa a 8 kg, ¿qué resultados de este paso cambian y cuáles no? Pruébalo cambiando el valor en tu copia de la misión, sin tocar `mision.json`."]),
    "2": dict(titulo="Paso 2 · Velocidad al apagarse el motor", teoria="mision_comun.html#paso-2",
              objetivo="Estimar qué velocidad debe tener el cohete al apagarse el motor para subir hasta el apogeo, sin aire.",
              salidas=[("v_b", "m/s", "velocidad al apagado")], previos=[],
              guia=["Plantea la conservación de la energía entre el apagado y el apogeo.",
                    "Despeja la velocidad y usa el apogeo de `mision.json`."],
              preguntas=["Este valor ignora el aire y supone que el motor se apaga a ras del suelo. Analiza cada simplificación por separado: ¿cada una hace que la velocidad real necesaria sea mayor o menor?",
                         "¿Por qué la masa del cohete no aparece en el resultado? ¿En qué paso empieza a importar?"]),
    "3": dict(titulo="Paso 3 · Impulso estimado a mano", teoria="mision_comun.html#paso-3",
              objetivo="Estimar el impulso total incluyendo la pérdida por gravedad mientras el motor empuja, primero con masa constante y luego con masa media.",
              salidas=[("I_masa_cte", "N·s", "impulso con masa constante"), ("t_b", "s", "tiempo de quemado con ese impulso"),
                       ("I_masa_media", "N·s", "impulso con la masa media durante el quemado")],
              previos=[("v_b", "m/s", 2)],
              guia=["Escribe el balance de impulso: lo que entrega el motor es lo que gana el cohete más lo que pierde por gravedad.",
                    "Con el empuje medio de `mision.json`, despeja el impulso y el tiempo de quemado.",
                    "Repite con la masa media (la mitad del propelente ya quemado): necesitas la masa de propelente, que depende del impulso y del impulso específico."],
              preguntas=["Calcula el impulso para un empuje medio de 1200 N y de 2400 N. ¿Por qué un motor con más empuje necesita menos impulso? ¿Tiene un límite esa ventaja?",
                         "La masa media da un impulso menor que la masa constante. ¿Cuál de las dos estimaciones está más cerca del vuelo real y qué le falta a las dos?"]),
    "4": dict(titulo="Paso 4 · Impulso requerido con vuelo simulado", teoria="mision_comun.html#paso-4",
              objetivo="Escribir una simulación del vuelo vertical con arrastre y masa variable, y buscar el impulso que lleva el cohete exactamente al apogeo.",
              salidas=[("I_req", "N·s", "impulso que da 1000 m de apogeo"), ("v_max", "m/s", "velocidad máxima del vuelo")],
              previos=[],
              guia=["Escribe una función `apogeo(I)` que integre el vuelo paso a paso en el tiempo (por ejemplo con dt = 1 ms): empuje, peso y arrastre con densidad del aire que baja con la altura.",
                    "Durante el quemado la masa baja al ritmo del gasto de propelente; después queda constante.",
                    "Busca el impulso que da el apogeo objetivo, por ejemplo con el método de bisección entre 1000 y 3000 N·s.",
                    "Grafica la altura y la velocidad en el tiempo para revisar que el vuelo tenga sentido."],
              preguntas=["¿Cuánto impulso extra pide el aire frente al paso 3? Repite con Cd = 0.6 y con Cd = 0.4: ¿la relación es lineal?",
                         "Reduce dt a la mitad. Si el resultado cambia más de 1 N·s, ¿qué te dice eso sobre tu integración?"]),
    "5": dict(titulo="Paso 5 · Margen de diseño y masa de propelente", teoria="mision_comun.html#paso-5",
              objetivo="Agregar el margen de diseño al impulso requerido y calcular la masa de propelente y el tiempo de quemado.",
              salidas=[("I_dis", "N·s", "impulso de diseño"), ("m_p", "kg", "masa de propelente"), ("t_b", "s", "tiempo de quemado de diseño")],
              previos=[("I_req", "N·s", 4)],
              guia=["Aplica el margen de `mision.json` al impulso requerido.",
                    "Con el impulso específico y la gravedad estándar, calcula la masa de propelente.",
                    "Con el empuje medio, calcula el tiempo de quemado."],
              preguntas=["El margen cubre incertidumbres. Nombra tres que vengan de pasos anteriores y estima, con números, cuál pesa más.",
                         "Si el impulso específico real fuera 95 s en vez de 104 s, ¿cuánto propelente más haría falta? ¿Seguiría cabiendo en 10 kg?"]),
    "6": dict(titulo="Paso 6 · Presupuesto de masa (parte común)", teoria="mision_comun.html#paso-6",
              objetivo="Repartir los 10 kg entre propelente, estructura del motor y resto del cohete, y hallar la fracción de propelente mínima.",
              salidas=[("zeta_min", "", "fracción de propelente mínima"), ("m_estr_max", "kg", "masa máxima de la estructura del motor")],
              previos=[("m_p", "kg", 5)],
              guia=["Escribe la suma de masas del cohete con la masa del resto de `mision.json`.",
                    "Despeja la masa máxima de la estructura y la fracción de propelente mínima."],
              preguntas=["¿Qué significa físicamente la fracción mínima? Explícalo sin fórmulas.",
                         "Si la carga útil sube 0.5 kg, ¿cuánto sube la fracción mínima? Con los valores típicos de acero y de aluminio de los ejemplos, ¿cuál material deja de servir primero?"]),
    "7": dict(titulo="Paso 7 · Volumen de propelente", teoria="mision_comun.html#paso-7",
              objetivo="Calcular el volumen que ocupa el propelente, que es el dato de partida de la geometría del grano.",
              salidas=[("V_p", "cm³", "volumen de propelente")],
              previos=[("m_p", "kg", 5)],
              guia=["Calcula la densidad real del grano colado con la densidad teórica y la fracción de `mision.json`.",
                    "Divide la masa entre la densidad y convierte a cm³."],
              preguntas=["La densidad real es el 95 % de la teórica. ¿De dónde viene ese 5 % y cómo lo medirías en el taller con una balanza y un calibrador?",
                         "Si el grano sale al 90 %, ¿qué cambia: el volumen, la masa o las dos? ¿Qué harías para seguir teniendo el mismo impulso?"]),
    "8_11": dict(titulo="Pasos 8 a 11 · Geometría del grano BATES", teoria="ejemplo_1.html#pasos-8-a-11",
                 objetivo="Dimensionar el grano BATES: alma, diámetros, largo neutro de cada segmento y número de segmentos, para tu variante.",
                 salidas=[("N", "", "número de segmentos"), ("D", "mm", "diámetro exterior del grano"),
                          ("d0", "mm", "diámetro inicial del núcleo"), ("L0", "mm", "largo de cada segmento")],
                 previos=[("V_p", "cm³", 7), ("t_b", "s", 5)],
                 guia=["Con la velocidad de regresión de `mision.json` y el tiempo de quemado, calcula el alma.",
                       "Relaciona el alma con el diámetro exterior y el del núcleo, y usa la condición de largo neutro.",
                       "Calcula el volumen de un segmento y el número de segmentos. Revisa que el tubo resultante quepa en el fuselaje.",
                       "Variante E3: fija N = 4 y recalcula. Anota qué criterio cambia."],
                 preguntas=["El alma no depende del material de la carcasa ni del número de segmentos. ¿Por qué? ¿Qué sí depende del número de segmentos?",
                            "Con menos segmentos cada uno es más largo. ¿Qué le pasa al diámetro y al tubo? ¿Sigue sirviendo el tubo comercial de 76.2 mm?"]),
    "F": dict(titulo="Pasos F1 a F3 · Geometría del grano Finocyl", teoria="ejemplo_3.html#paso-f1",
              objetivo="Diseñar un Finocyl para el tubo de aluminio: elegir núcleo, número y tamaño de aletas, y el largo, con los criterios del ejemplo 3.",
              salidas=[("D", "mm", "diámetro exterior del grano"), ("L", "mm", "largo del grano"), ("t95", "s", "tiempo en quemar el 95 % del propelente"),
                       ("G", "kg/(m²·s)", "flujo másico máximo por el puerto"), ("variacion_Ab", "%", "variación del área de quemado entre 0 y 90 %")],
              previos=[("V_p", "cm³", 7), ("t_b", "s", 5)],
              guia=["El diámetro del grano lo fija el tubo de aluminio y el espesor de liner que elijas. Justifica el liner.",
                    "Puedes usar `traer_script('finocyl_geom.py')` y luego `import finocyl_geom` para calcular el área de quemado, o escribir tu propio método.",
                    "Haz una búsqueda sobre núcleo, aletas y largo. Criterios: 95 % quemado en el tiempo de diseño ± 5 %, G ≤ 1400 kg/(m²·s) y la menor variación de área.",
                    "Grafica el área de quemado contra el espesor quemado para tu elección."],
              preguntas=["¿Por qué las aletas hacen el empuje más neutro? ¿Qué pasa con el flujo másico en el puerto si agregas aletas?",
                         "Con aluminio el liner puede ser más fino. ¿Lo aprovechas para un grano más grande o para más margen térmico? Justifica con números."]),
    "12": dict(titulo="Paso 12 · Dimensiones del tubo del motor", teoria="ejemplo_1.html#paso-12",
               objetivo="Calcular el diámetro interior y el largo del tubo con el grano, la holgura y el liner, y elegir un tubo comercial.",
               salidas=[("D_int_tubo", "mm", "diámetro interior del tubo"), ("L_tubo", "mm", "largo del tubo")],
               previos=[("D", "mm", "8_11"), ("L0", "mm", "8_11"), ("N", "", "8_11")],
               guia=["Suma al diámetro del grano la holgura por lado y el liner por lado.",
                     "Suma los largos: segmentos, separaciones, tapa y espacio de la tobera.",
                     "Busca un tubo comercial que cumpla y revisa que quepa en el fuselaje."],
               preguntas=["¿Qué decide el espesor del liner: la protección térmica o el espacio que queda entre el grano y el tubo comercial? Justifícalo con tus números.",
                          "Si el tubo comercial que encuentras es 1 mm más ancho por dentro de lo que necesitas, ¿qué opciones tienes y cuál eliges?"]),
}


def md(texto):
    return {"cell_type": "markdown", "metadata": {}, "source": texto}


def code(texto):
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": texto}


def cuaderno(clave, p):
    celdas = [md(f"# {p['titulo']}\n\n"
                 f"**Objetivo.** {p['objetivo']}\n\n"
                 f"**Teoría:** [{p['titulo'].split('·')[0].strip()} en la guía]({SITIO}{p['teoria']}). Léela antes de programar.\n\n"
                 "**Reglas del ejercicio**\n"
                 "1. Escribe cada ecuación en una celda de texto antes de programarla y explica qué es cada término.\n"
                 "2. Toma los datos de `M` (la misión). No escribas números de la misión a mano.\n"
                 "3. Toda suposición tuya va explicada en tu `documento.md`, con cuánto cambia el resultado si no se cumple.\n"
                 "4. El cuaderno debe funcionar de arriba abajo con *Entorno de ejecución → Reiniciar y ejecutar todo*.\n\n"
                 "**Qué debe imprimir al final:**\n\n" +
                 "\n".join(f"- `{k}` en {u or 'sin unidad'}: {d}" for k, u, d in p["salidas"])),
              code(PREPARAR)]
    if p["previos"]:
        celdas.append(md("## Datos de tus pasos anteriores\n\nCopia aquí **tus** resultados, no los de la guía. "
                         "Si tu valor de un paso anterior cambia, actualízalo aquí."))
        celdas.append(code("\n".join(f"{k} = None  # [{u}] tu resultado del paso {n}" for k, u, n in p["previos"])))
    for i, g in enumerate(p["guia"], 1):
        celdas.append(md(f"## {i}. {g}\n\n*Escribe aquí la ecuación y qué significa cada término.*"))
        celdas.append(code("# Tu cálculo\n"))
    celdas.append(md("## Resultados\n\nReemplaza cada `None` por la variable que calculaste."))
    celdas.append(code("\n".join(f'resultado("{k}", None, "{u}")' for k, u, _ in p["salidas"])))
    celdas.append(md("## Para pensar\n\nResponde en tu `documento.md`, con números de tu cuaderno:\n\n" +
                     "\n".join(f"{i}. {q}" for i, q in enumerate(p["preguntas"], 1))))
    celdas.append(md("## Cómo entregar\n\n"
                     "1. *Entorno de ejecución → Reiniciar y ejecutar todo*: revisa que no haya errores.\n"
                     "2. *Archivo → Guardar una copia en GitHub* → repositorio `ATLASX-ROCKETRY/motor-solido`, "
                     f"tu rama `ejercicios/tu-usuario`, ruta `ejercicios/entregas/tu-usuario/paso_{clave}.ipynb`.\n"
                     "3. Escribe un mensaje de commit que diga qué hiciste, por ejemplo *Paso 2: velocidad al apagado*.\n"
                     "4. En GitHub abre el pull request. La comprobación automática ejecuta tu cuaderno y muestra tu tabla de resultados.\n\n"
                     "Guía completa: [Cómo aportar](https://github.com/ATLASX-ROCKETRY/motor-solido/blob/main/CONTRIBUTING.md)."))
    return {"cells": celdas, "metadata": {"colab": {"provenance": []}, "kernelspec": {"display_name": "Python 3", "name": "python3"},
                                          "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 0}


COLAB = "https://colab.research.google.com/github/ATLASX-ROCKETRY/motor-solido/blob/main/ejercicios/plantillas/"

ENCABEZADO = """# Ejercicios — Diseña tu propio motor

Esta sección es para **aprender diseñando**. Cada estudiante rehace la cadena de diseño desde el paso 1 con su propio código y luego diseña una variante del motor. No hay casillas para poner un valor y ver el resultado: cada paso se resuelve **escribiendo un cuaderno de Colab**, explicándolo en un documento y entregándolo por pull request. El cuaderno y el documento quedan como **commits a tu nombre** en el repositorio.

Se empieza desde el paso 1 aunque la misión común ya esté resuelta: si el equipo cambia un requisito (por ejemplo, baja la masa), basta con cambiar `ejercicios/mision.json` y volver a ejecutar los cuadernos.

**Columnas:** Qué tienes que hacer | Pistas y comprobación

## Cómo leer este documento

- **Qué tienes que hacer** (izquierda): el objetivo del paso, la teoría que hay que leer, la plantilla de Colab y lo que el cuaderno debe imprimir.
- **Pistas y comprobación** (derecha): por dónde empezar, qué revisa la comprobación automática y preguntas para pensar, que se responden en tu documento con números de tu cuaderno.

**Secuencia:** Elige tu motor → Cómo entregar un paso → %s → Cómo se revisa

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
"""

PIE = """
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
"""


def fila_md(clave, p):
    colab = f"{COLAB}paso_{clave}.ipynb"
    teoria = p["teoria"].replace("mision_comun.html", "00_mision_comun.md").replace("ejemplo_1.html", "ejemplo_1_bates_acero304.md").replace("ejemplo_3.html", "ejemplo_3_finocyl_acero304.md")
    previos = ", ".join(f"`{k}` (paso {n})" for k, u, n in p["previos"]) or "solo `mision.json`"
    salidas = "\n".join(f"| `{k}` | {u or '—'} | {d} |" for k, u, d in p["salidas"])
    pistas = "\n".join(f"{i}. {g}" for i, g in enumerate(p["guia"], 1))
    preguntas = "\n".join(f"- {q}" for q in p["preguntas"])
    nombre = p["titulo"].split("·")[0].strip()
    tema = p["titulo"].split("·")[1].strip()
    return f"""## {nombre} — {tema}

**Objetivo:** {p["objetivo"]}

**Viene de:** {previos}.

**Qué se obtiene:** tu cuaderno `paso_{clave}.ipynb` y la sección del paso en tu `documento.md`.

<table>
<tr><th width="60%">Qué tienes que hacer</th><th width="40%">Pistas y comprobación</th></tr>
<tr>
<td valign="top">

#### 1. Lee la teoría

[{nombre} en la guía]({teoria}): ecuaciones, términos y suposiciones.

#### 2. Abre la plantilla

**[Abrir paso_{clave}.ipynb en Colab]({colab})**

#### 3. Tu cuaderno debe imprimir

| Resultado | Unidad | Qué es |
|---|---|---|
{salidas}

</td>
<td valign="top">

#### Por dónde empezar

{pistas}

#### Para pensar

{preguntas}

</td>
</tr>
</table>

> **Resultado del {nombre.lower()}:** tu cuaderno imprime {", ".join(f"`{k}`" for k, _, _ in p["salidas"])} y la comprobación automática lo compara con la guía.
>
> **Con este resultado →** entrega el paso por pull request y sigue con el siguiente.

---
"""


def pagina():
    secuencia = " → ".join(p["titulo"].split("·")[0].strip() for p in PASOS.values())
    cuerpo = "".join(fila_md(k, p) for k, p in PASOS.items())
    return ENCABEZADO % secuencia + cuerpo + PIE


if __name__ == "__main__":
    ruta = os.path.join(AQUI, "..", "..", "ejemplos", "ejercicios.md")
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(pagina())
    for clave, p in PASOS.items():
        with open(os.path.join(AQUI, f"paso_{clave}.ipynb"), "w", encoding="utf-8") as f:
            json.dump(cuaderno(clave, p), f, ensure_ascii=False, indent=1)
    print("plantillas:", ", ".join(f"paso_{k}.ipynb" for k in PASOS))
