"""Comprueba las cuentas escritas en ejemplos/00_mision_comun.md.

Alcance: paso 1, propelente y paso 2.

Qué hace
--------
1. Lee los datos de entrada en las tablas del documento (masa, apogeo, diámetro...).
2. Rehace cada cuenta con esos datos.
3. Compara el resultado con el número escrito, con la precisión con que está escrito:
   "47 N" se acepta si la cuenta da entre 46.5 y 47.5.
4. Compara los datos de entrada con scripts/comun.py.

Mensajes
--------
OK         el número escrito coincide con la cuenta
ERROR      no coincide: hay que corregir el documento o el código
NO ESTÁ    no se encontró el número. Si solo cambió la redacción, hay que
           actualizar el patrón de búsqueda en este script
PENDIENTE  diferencia conocida que se resolverá en un paso posterior

Lo que NO comprueba: que los supuestos sean razonables ni que las fuentes digan
lo que se cita. Eso lo revisan las personas.

Uso:  python3 scripts/verificar_documento.py [otro_documento.md]
Termina con código 1 si hay algún ERROR o NO ESTÁ. Solo usa la biblioteca estándar.
"""
import math
import os
import re
import sys

import comun

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCUMENTO = os.path.join(RAIZ, "ejemplos", "00_mision_comun.md")

NUM = r"([−-]?\d+(?:(?:\\,|\s)\d{3})*(?:\.\d+)?)"   # 9.81, −0.314, 19\,620
R_TIERRA = 6371e3    # radio medio de la Tierra [m]

conteo = {"OK": 0, "ERROR": 0, "NO ESTÁ": 0, "PENDIENTE": 0}


def informar(estado, nombre, detalle=""):
    conteo[estado] += 1
    print(f"{estado:<10}{nombre:<46}{detalle}")


def seccion(texto, titulo):
    """Texto desde '## titulo' hasta el siguiente '## '."""
    m = re.search(rf"^## {re.escape(titulo)}.*?(?=^## |\Z)", texto, flags=re.M | re.S)
    if not m:
        sys.exit(f"No se encontró la sección '{titulo}' en el documento.")
    return m.group(0)


def a_numero(escrito):
    """Devuelve (valor, media unidad del último decimal escrito)."""
    limpio = re.sub(r"\\,|\s", "", escrito).replace("−", "-")
    decimales = len(limpio.split(".")[1]) if "." in limpio else 0
    return float(limpio), 0.5 * 10**-decimales


def leer(texto, patron, nombre):
    """Lee un dato de entrada. Sin ese dato no se puede seguir."""
    m = re.search(patron.replace("NUM", NUM), texto)
    if not m:
        sys.exit(f"NO ESTÁ el dato de entrada '{nombre}'. Revisar el documento o el patrón.")
    return a_numero(m.group(1))[0]


def comprobar(nombre, texto, patron, calculado, unidad=""):
    """Compara cada aparición de `patron` (NUM = el número) con la cuenta."""
    escritos = [m.group(1) for m in re.finditer(patron.replace("NUM", NUM), texto)]
    if not escritos:
        informar("NO ESTÁ", nombre, f"la cuenta da {calculado:.5g} {unidad}")
    for escrito in escritos:
        valor, tolerancia = a_numero(escrito)
        bien = abs(valor - calculado) <= tolerancia * (1 + 1e-9)
        informar("OK" if bien else "ERROR", nombre,
                 f"escrito {valor:g}, cuenta {calculado:.5g} {unidad}")


def comparar_codigo(nombre, documento, codigo, pendiente=""):
    """Compara un dato del documento con el de scripts/comun.py."""
    if math.isclose(documento, codigo, rel_tol=1e-3):
        informar("OK", nombre, f"documento y comun.py: {documento:g}")
    else:
        informar("PENDIENTE" if pendiente else "ERROR", nombre,
                 f"documento {documento:g}, comun.py {codigo:g}. {pendiente}".strip())


def revisar(texto):
    p1, prop, p2 = (seccion(texto, t) for t in ("Paso 1 —", "Propelente —", "Paso 2 —"))
    g, g0 = comun.G, comun.G0

    print("\n--- Paso 1: requisitos ---")
    m0 = leer(p1, r"\| \$m_0\$ \|[^|]*\| NUM kg", "masa al despegue")
    h_ap = leer(p1, r"\| \$h_\{ap\}\$ \|[^|]*\| NUM m", "apogeo")
    d = leer(p1, r"\| \$D_\{cohete\}\$ \|[^|]*\| NUM mm", "diámetro") / 1000
    fw = leer(p1, r"Relación mínima de NUM a 1", "empuje/peso mínimo")
    area = math.pi * d**2 / 4
    comprobar("Peso al despegue", p1, r"= NUM\$ N,", m0 * g, "N")
    comprobar("Empuje mínimo reglamentario", p1, r"= NUM\\ \\text\{N\}\$\$", fw * m0 * g, "N")
    comprobar("Empuje mínimo en el resultado", p1, r"\\ge\$ NUM N\)", fw * m0 * g, "N")
    comprobar("Área frontal en cm²", p1, r"\\approx\s?NUM\\,\\mathrm\{cm\^2\}", area * 1e4, "cm²")
    comprobar("Área frontal en m²", p1, r"\\approx\s?NUM\\,\\mathrm\{m\^2\}", area, "m²")

    print("\n--- Propelente ---")
    isp = leer(prop, r"\| Impulso específico \| NUM s", "impulso específico")
    rho_ideal = leer(prop, r"\| \$\\rho_\{ideal\}\$ \|[^|]*\| NUM kg", "densidad ideal")
    fraccion = leer(prop, r"\| Supuesto: NUM % del ideal", "fracción de densidad") / 100
    rho_p = fraccion * rho_ideal
    comprobar("Densidad estimada", prop, r"NUM(?:\\ \\text\{kg/m\}\^3| kg/m³ \| Supuesto)", rho_p, "kg/m³")
    for fila in re.finditer(rf"\| (?:\*\*)?{NUM} s(?:\*\*)? \| (?:\*\*)?{NUM} N·s/kg", prop):
        isp_fila = a_numero(fila.group(1))[0]
        comprobar(f"Impulso por masa con Isp = {isp_fila:g} s", fila.group(0),
                  r"NUM N·s/kg", isp_fila * g0, "N·s/kg")

    tramos = [[a_numero(x)[0] for x in f] for f in re.findall(
        rf"^\| (?:\*\*)?{NUM}–{NUM}(?:\*\*)? \| (?:\*\*)?{NUM}(?:\*\*)? \| (?:\*\*)?{NUM}(?:\*\*)? \|",
        prop, flags=re.M)]
    if len(tramos) != len(comun.VIEILLE):
        informar("NO ESTÁ", "Tabla de a y n",
                 f"{len(tramos)} tramos leídos, comun.py tiene {len(comun.VIEILLE)}")
    for (p_min, p_max, a, n), (_, _, a_cod, n_cod) in zip(tramos, comun.VIEILLE):
        comparar_codigo(f"a en {p_min:g}–{p_max:g} MPa", a, a_cod)
        comparar_codigo(f"n en {p_min:g}–{p_max:g} MPa", n, n_cod)
    p_uso = leer(prop, r"\*\*Ejemplo de uso\*\* a NUM MPa", "presión del ejemplo")
    tramo = next((t for t in tramos if t[0] <= p_uso <= t[1]), None)
    if tramo:
        p_min, p_max, a, n = tramo
        comprobar("Velocidad de regresión del ejemplo", prop, r"= NUM\\ \\text\{mm/s\}", a * p_uso**n, "mm/s")
        comprobar("Regresión al inicio del tramo", prop, r"baja de NUM a", a * p_min**n, "mm/s")
        comprobar("Regresión al final del tramo", prop, r"baja de [\d.]+ a NUM mm/s", a * p_max**n, "mm/s")

    print("\n--- Paso 2: velocidad ---")
    def v_b(h_b):
        return math.sqrt(2 * g * (h_ap - h_b))
    comprobar("2·g·h_ap", p2, r"1000\} = \\sqrt\{NUM\}", 2 * g * h_ap, "m²/s²")
    comprobar("v_b con h_b = 0", p2, r"1000\} = \\sqrt\{[^}]*\} \\approx NUM\\ \\text\{m/s\}", v_b(0), "m/s")
    comprobar("2·g·(h_ap − 100)", p2, r"\(1000 - 100\)\} = \\sqrt\{NUM\}", 2 * g * (h_ap - 100), "m²/s²")
    comprobar("v_b en la cuenta con h_b = 100 m", p2,
              r"\(1000 - 100\)\} = \\sqrt\{[^}]*\} \\approx NUM\\ \\text\{m/s\}", v_b(100), "m/s")
    comprobar("v_b en el resultado", p2, r"\$v_b \\approx\$ \*\*NUM m/s", v_b(0), "m/s")
    alturas = re.findall(rf"^\| {NUM} m \| {NUM} m/s \|", p2, flags=re.M)
    if not alturas:
        informar("NO ESTÁ", "Tabla de v_b según h_b", "no se leyó ninguna fila")
    for h_b, _ in alturas:
        comprobar(f"v_b con h_b = {h_b} m", p2, rf"\| {h_b} m \| NUM m/s", v_b(a_numero(h_b)[0]), "m/s")
    # Con v redondeada a 140 m/s, como en el documento
    comprobar("Arrastre estimado", p2, r"\\approx NUM\\ \\text\{N\}\$\$",
              0.5 * comun.RHO0 * round(v_b(0))**2 * comun.CD * area, "N")
    comprobar("Área usada en el arrastre", p2, r"\(0\.5\)\(NUM\)", area, "m²")
    comprobar("g a la altura del apogeo", p2, r"\$g\$ = NUM \$g(?:_0|\(0\))\$", (R_TIERRA / (R_TIERRA + h_ap))**2, "g(0)")
    comprobar("v_b en km/h", p2, r"m/s son unos NUM km/h", round(v_b(0)) * 3.6, "km/h")
    v_pelota = leer(p2, r"sale de la mano a NUM m/s", "velocidad de la pelota")
    comprobar("Altura de la pelota", p2, r"9\.81\} \\approx NUM\\ \\text\{m\}", v_pelota**2 / (2 * g), "m")
    comprobar("Cociente de velocidades", p2, r"va NUM veces más rápido", round(v_b(0)) / v_pelota)
    comprobar("Cociente de alturas", p2, r"\$28\^2 = NUM\$", (round(v_b(0)) / v_pelota)**2)

    print("\n--- Datos del documento y del código ---")
    comparar_codigo("Masa al despegue [kg]", m0, comun.M0)
    comparar_codigo("Apogeo [m]", h_ap, comun.H_AP)
    comparar_codigo("Empuje/peso mínimo", fw, comun.FW_MIN)
    comparar_codigo("Impulso específico [s]", isp, comun.ISP)
    comparar_codigo("Densidad estimada [kg/m³]", rho_p, comun.RHO_P)
    comparar_codigo("Diámetro [m]", d, comun.D_COHETE,
                    "Se cambia al recalcular desde el paso 4.")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ruta = sys.argv[1] if len(sys.argv) > 1 else DOCUMENTO
    print("Documento:", ruta)
    with open(ruta, encoding="utf-8") as archivo:
        revisar(archivo.read())
    print("\nResumen: " + ", ".join(f"{n} {estado}" for estado, n in conteo.items()))
    sys.exit(1 if conteo["ERROR"] or conteo["NO ESTÁ"] else 0)
