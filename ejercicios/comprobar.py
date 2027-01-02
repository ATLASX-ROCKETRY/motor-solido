"""Comprueba los ejercicios entregados en ejercicios/entregas/<usuaria>/.

Qué hace
--------
1. Busca los cuadernos (paso_1.ipynb, paso_2.ipynb, ...) o scripts (paso_1.py, ...)
   de cada carpeta de entrega.
2. Los ejecuta de principio a fin, como si fuera la primera vez. Si un cuaderno
   solo funciona porque en Colab se ejecutaron celdas en otro orden, aquí falla.
3. Lee las líneas que imprime con este formato:
       RESULTADO v_b = 140.07 m/s
4. Compara cada valor con la referencia de la guía (referencia.json), pero solo si
   mision.json no cambió. Si el equipo cambió la misión, muestra los valores sin
   comparar.
5. Revisa que documento.md tenga una sección "## Paso N" por cada cuaderno.

Mensajes
--------
OK               el valor coincide con la guía dentro de la tolerancia
REVISAR          no coincide: puede ser un error o una suposición distinta.
                 Hay que explicarlo en documento.md; la revisora decide
FALTA            el cuaderno no imprime un resultado obligatorio
ERROR            el cuaderno no se pudo ejecutar
SIN REFERENCIA   no hay valor de la guía para comparar (diseño nuevo o misión cambiada)

Termina con código 1 si hay algún ERROR o FALTA. REVISAR no bloquea: es una
conversación con la revisora, no una nota.

Uso:
    python3 ejercicios/comprobar.py             # todas las entregas
    python3 ejercicios/comprobar.py ana maria   # solo esas carpetas
"""
import json
import os
import re
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.abspath(__file__))
ENTREGAS = os.path.join(RAIZ, "entregas")
SITIO = "https://atlasx-rocketry.github.io/motor-solido/ejemplos/"
PAGINAS = {"00_mision_comun.md": "mision_comun.html", "ejemplo_2_bates_al6061.md": "ejemplo_2.html"}
PATRON = re.compile(r"^RESULTADO\s+([A-Za-z_][A-Za-z0-9_]*)\s*=\s*([-+0-9.eE]+)\s*(.*)$")


def cargar(nombre):
    with open(os.path.join(RAIZ, nombre), encoding="utf-8") as f:
        return json.load(f)


def codigo_de_cuaderno(ruta):
    """Une las celdas de código de un .ipynb en un script. Omite las líneas
    mágicas de Colab (%, !), que no son Python."""
    with open(ruta, encoding="utf-8") as f:
        nb = json.load(f)
    partes = []
    for celda in nb.get("cells", []):
        if celda.get("cell_type") != "code":
            continue
        fuente = celda.get("source", "")
        fuente = "".join(fuente) if isinstance(fuente, list) else fuente
        lineas = [l for l in fuente.splitlines() if not l.lstrip().startswith(("%", "!"))]
        partes.append("\n".join(lineas))
    return "\n\n".join(partes)


def ejecutar(ruta):
    """Ejecuta un cuaderno o script en su carpeta. Devuelve (salida, error)."""
    carpeta = os.path.dirname(ruta)
    if ruta.endswith(".ipynb"):
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, dir=carpeta, encoding="utf-8") as tmp:
            tmp.write(codigo_de_cuaderno(ruta))
            script = tmp.name
    else:
        script = ruta
    entorno = dict(os.environ, MPLBACKEND="Agg", PYTHONIOENCODING="utf-8")
    try:
        p = subprocess.run([sys.executable, os.path.basename(script)], cwd=carpeta, env=entorno,
                           capture_output=True, text=True, timeout=300)
        error = None if p.returncode == 0 else (p.stderr.strip().splitlines() or ["error sin mensaje"])[-1]
        return p.stdout, error
    except subprocess.TimeoutExpired:
        return "", "tardó más de 5 minutos"
    finally:
        if script != ruta:
            os.remove(script)


def leer_resultados(salida):
    res = {}
    for linea in salida.splitlines():
        m = PATRON.match(linea.strip())
        if m:
            res[m.group(1)] = (float(m.group(2)), m.group(3).strip())
    return res


def enlace(doc):
    base, _, ancla = doc.partition("#")
    return SITIO + PAGINAS.get(base, base) + ("#" + ancla if ancla else "")


def comprobar_usuaria(usuaria, ref, mision_igual):
    carpeta = os.path.join(ENTREGAS, usuaria)
    variante = ""
    if os.path.exists(os.path.join(carpeta, "variante.txt")):
        variante = open(os.path.join(carpeta, "variante.txt"), encoding="utf-8").read().strip().upper()
    doc = ""
    if os.path.exists(os.path.join(carpeta, "documento.md")):
        doc = open(os.path.join(carpeta, "documento.md"), encoding="utf-8").read()
    archivos = {}
    for nombre in sorted(os.listdir(carpeta)):
        m = re.match(r"paso_([0-9A-Za-z_]+)\.(ipynb|py)$", nombre)
        if m:
            archivos.setdefault(m.group(1), os.path.join(carpeta, nombre))  # .ipynb antes que .py
    filas, bloquea = [], False
    if not archivos:
        filas.append(("—", "—", "—", "—", "FALTA", "no hay cuadernos paso_N.ipynb"))
        return filas, True, variante
    def clave_orden(p):
        n = re.match(r"\d+", p)
        return (int(n.group()) if n else 99, p)
    for paso in sorted(archivos, key=clave_orden):
        salida, error = ejecutar(archivos[paso])
        if error:
            filas.append((paso, "—", "—", "—", "ERROR", error[:160]))
            bloquea = True
            continue
        res = leer_resultados(salida)
        ref_paso = ref["pasos"].get(paso) or ref["variantes"].get(variante, {}).get("pasos", {}).get(paso, {})
        for clave in ref["obligatorios"].get(paso, []):
            if clave not in res:
                filas.append((paso, clave, "—", "—", "FALTA", "imprime: RESULTADO %s = valor unidad" % clave))
                bloquea = True
        for clave, (valor, unidad) in res.items():
            if clave in ref_paso and mision_igual:
                v_ref, u_ref, tol, fuente = ref_paso[clave]
                dif = abs(valor - v_ref) / abs(v_ref) if v_ref else abs(valor)
                estado = "OK" if dif <= tol + 1e-9 else "REVISAR"
                nota = "" if estado == "OK" else "diferencia de %.1f %%: [ver la guía](%s)" % (100 * dif, enlace(fuente))
                filas.append((paso, clave, "%.4g %s" % (valor, unidad), "%.4g %s" % (v_ref, u_ref), estado, nota))
            else:
                motivo = "misión cambiada" if clave in ref_paso else "diseño propio"
                filas.append((paso, clave, "%.4g %s" % (valor, unidad), "—", "SIN REFERENCIA", motivo))
        inicio = paso.split("_")[0]
        patron_doc = r"^##\s+Pasos?\s+F" if inicio.upper() == "F" else r"^##\s+Pasos?\s+%s(?!\d)" % re.escape(inicio)
        if not re.search(patron_doc, doc, flags=re.M | re.I):
            filas.append((paso, "documento", "—", "—", "REVISAR", "falta la sección '## Paso %s' en documento.md" % paso))
    return filas, bloquea, variante


def main():
    ref, mision = cargar("referencia.json"), cargar("mision.json")
    mision_igual = {k: v for k, v in mision.items() if not k.startswith("_")} == ref["mision_base"]
    pedidas = [u for u in sys.argv[1:] if u.strip()]
    usuarias = pedidas or sorted(d for d in os.listdir(ENTREGAS) if os.path.isdir(os.path.join(ENTREGAS, d)))
    usuarias = [u for u in usuarias if os.path.isdir(os.path.join(ENTREGAS, u))]
    informe, falla = ["# Comprobación de ejercicios", ""], False
    if not mision_igual:
        informe += ["> La misión cambió respecto a la guía: los valores se muestran sin comparar.", ""]
    if not usuarias:
        informe.append("No hay entregas para comprobar.")
    for u in usuarias:
        filas, bloquea, variante = comprobar_usuaria(u, ref, mision_igual)
        falla |= bloquea
        nombre_var = ref["variantes"].get(variante, {}).get("nombre", "sin variante.txt")
        informe += ["## %s · %s %s" % (u, variante or "—", "(" + nombre_var + ")"), "",
                    "| Paso | Resultado | Su valor | Guía | Estado | Nota |", "|---|---|---|---|---|---|"]
        informe += ["| %s | %s | %s | %s | **%s** | %s |" % f for f in filas]
        informe.append("")
    texto = "\n".join(informe)
    print(texto)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(texto + "\n")
    sys.exit(1 if falla else 0)


if __name__ == "__main__":
    main()
