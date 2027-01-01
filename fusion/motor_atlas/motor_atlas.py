"""Motor KNSB de ATLAS X — modelo 3D en Fusion 360.

Construye el motor de los ejemplos con las medidas de la guía:
  - tubo de la carcasa con los agujeros de los pernos radiales,
  - liner,
  - granos (BATES de 5 segmentos o Finocyl de 12 aletas),
  - tapa delantera aligerada con ranura de O-ring,
  - tobera (A: acero de una pieza; B: cuerpo de aluminio + inserto de grafito).

Cómo usarlo en Fusion 360:
  Utilidades → Complementos → Scripts y complementos → pestaña Scripts → "+"
  → elegir la carpeta motor_atlas → seleccionar motor_atlas → Ejecutar.
  Pregunta qué ejemplo (1, 2 o 3) y qué tobera (A o B), y crea un diseño nuevo.

Convenciones: eje del motor = eje Z; z = 0 en el extremo delantero del tubo;
la tobera queda hacia +Z. Fusion trabaja internamente en cm: el script
convierte desde mm.

Las medidas salen de los documentos de la guía (ejemplos 1 a 3, carcasa
pasos 18 a 21 y tobera pasos 22 a 25). Si se cambia una medida aquí, hay
que volver a ejecutar el script.
"""
import math
import traceback

try:
    import adsk.core
    import adsk.fusion
except ImportError:          # permite probar la geometría fuera de Fusion
    adsk = None

# ---------------------------------------------------------------------------
# Medidas [mm]
# ---------------------------------------------------------------------------
COMUN = dict(
    De=76.2,            # diámetro exterior del tubo (3")
    delta=0.25,         # holgura radial grano-liner
    L_tapa=25.0,        # largo de la tapa y del tapón de la tobera dentro del tubo
    L_extra=10.0,       # holgura axial total en la cámara
    d_perno=5.0,        # pernos M5
    e_perno=10.0,       # centro del agujero al extremo del tubo
    prof_rosca=8.0,     # profundidad del agujero roscado en la tapa
    d_t=26.7,           # garganta
    eps=4.0,            # relación de expansión
    a_conv=45.0,        # semiángulo de la convergente [°]
    a_div=15.0,         # semiángulo de la divergente [°]
    L_garg=2.0,         # tramo recto de la garganta
    escalon=3.0,        # escalón radial a la entrada de la convergente
)

EJEMPLOS = {
    "1": dict(nombre="Ejemplo 1 - BATES + acero 304", t=1.24, tubo="acero",
              grano="BATES", D=67.35, d0=49.62, L0=125.84, N=5, sep=2.0, n_pernos=15),
    "2": dict(nombre="Ejemplo 2 - BATES + aluminio 6061-T6", t=3.18, tubo="aluminio",
              grano="BATES", D=67.35, d0=49.62, L0=125.84, N=5, sep=2.0, n_pernos=6),
    "3": dict(nombre="Ejemplo 3 - Finocyl + acero 304", t=1.24, tubo="acero",
              grano="Finocyl", D=67.35, r_c=22.0, n_f=12, w_f=4.0, R_f=25.0, L=540.4,
              n_pernos=15, d_t=26.5),
}

RHO = {"acero": 8000.0, "aluminio": 2700.0, "acero_tobera": 7850.0,
       "grafito": 1800.0, "knsb": 1749.0, "liner": 1100.0}


# ---------------------------------------------------------------------------
# Geometría (independiente de Fusion)
# ---------------------------------------------------------------------------
def medidas(ej):
    m = dict(COMUN)
    m.update(EJEMPLOS[ej])
    m["Di"] = m["De"] - 2 * m["t"]
    m["Ri"] = m["Di"] / 2
    m["e_liner"] = (m["Di"] - m["D"] - 2 * m["delta"]) / 2
    if m["grano"] == "BATES":
        m["L_grano"] = m["N"] * m["L0"] + (m["N"] - 1) * m["sep"]
    else:
        m["L_grano"] = m["L"]
    m["L_tubo"] = m["L_grano"] + 2 * m["L_tapa"] + m["L_extra"]
    rt = m["d_t"] / 2
    m["rt"] = rt
    m["re"] = rt * math.sqrt(m["eps"])
    m["R_ent"] = m["Ri"] - m["escalon"]
    m["L_conv"] = (m["R_ent"] - rt) / math.tan(math.radians(m["a_conv"]))
    m["L_div"] = (m["re"] - rt) / math.tan(math.radians(m["a_div"]))
    return m


def perfil_tobera_A(m):
    """Contorno (r, z) de la tobera de acero de una pieza."""
    z0 = m["L_tubo"] - m["L_tapa"]
    rt, re, Ri, Re_, Lc, Ld, Lg = m["rt"], m["re"], m["Ri"], m["R_ent"], m["L_conv"], m["L_div"], m["L_garg"]
    zt = z0 + m["L_tapa"]              # inicio de la garganta = extremo del tubo
    ze = zt + Lg + Ld
    return [(Re_, z0), (Ri, z0), (Ri, zt), (rt + 6, zt), (rt + 6, zt + Lg), (rt + 4, zt + Lg),
            (re + 4, ze), (re, ze), (rt, zt + Lg), (rt, zt), (Re_, zt - Lc)]


def perfiles_tobera_B(m):
    """Contornos (r, z) del inserto de grafito y del cuerpo de aluminio."""
    z0 = m["L_tubo"] - m["L_tapa"]
    rt, re, Ri, Re_, Lc, Ld, Lg = m["rt"], m["re"], m["Ri"], m["R_ent"], m["L_conv"], m["L_div"], m["L_garg"]
    zt = z0 + m["L_tapa"]
    ze = zt + Lg + Ld
    R_ins = rt + 8
    tanc = math.tan(math.radians(m["a_conv"]))
    zi = zt - (R_ins - rt) / tanc      # donde la convergente tiene radio R_ins
    grafito = [(R_ins, zi), (R_ins, zt + Lg), (rt + 5, zt + Lg), (re + 5, ze), (re, ze),
               (rt, zt + Lg), (rt, zt)]
    aluminio = [(Re_, z0), (Ri, z0), (Ri, zt), (rt + 11, zt), (rt + 11, zt + Lg), (rt + 8, zt + Lg),
                (re + 8, ze), (re + 5, ze), (rt + 5, zt + Lg), (R_ins, zt + Lg), (R_ins, zi),
                (Re_, zt - Lc)]
    return grafito, aluminio


def volumen_revolucion(pts):
    """Volumen de un contorno (r, z) cerrado girado 360° (teorema de Pappus)."""
    A = cx = 0.0
    n = len(pts)
    for i in range(n):
        r1, z1 = pts[i]
        r2, z2 = pts[(i + 1) % n]
        c = r1 * z2 - r2 * z1
        A += c
        cx += (r1 + r2) * c
    A /= 2
    cx /= (6 * A)
    return abs(2 * math.pi * cx * A)


def masas_estimadas(m, tobera):
    """Masas [kg] con fórmulas simples, para comparar con Fusion."""
    mm3 = 1e-9
    tubo = RHO[m["tubo"]] * math.pi / 4 * (m["De"]**2 - m["Di"]**2) * m["L_tubo"] * mm3
    liner = RHO["liner"] * math.pi / 4 * (m["Di"]**2 - (m["D"] + 2 * m["delta"])**2) * m["L_grano"] * mm3
    tapa = RHO["aluminio"] * (math.pi * m["Ri"]**2 * m["L_tapa"]
                              - math.pi * (0.7 * m["Ri"])**2 * 12.0) * mm3
    if tobera == "A":
        tob = {"acero": RHO["acero_tobera"] * volumen_revolucion(perfil_tobera_A(m)) * mm3}
    else:
        g, a = perfiles_tobera_B(m)
        tob = {"grafito": RHO["grafito"] * volumen_revolucion(g) * mm3,
               "aluminio": RHO["aluminio"] * volumen_revolucion(a) * mm3}
    return dict(tubo=tubo, liner=liner, tapa=tapa, tobera=tob)


# ---------------------------------------------------------------------------
# Construcción en Fusion 360
# ---------------------------------------------------------------------------
def cm(x_mm):
    return x_mm / 10.0


def _val(x_mm):
    return adsk.core.ValueInput.createByReal(cm(x_mm))


def nuevo_componente(root, nombre):
    occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    occ.component.name = nombre
    return occ.component


def perfil_por_area(sketch, area_mm2):
    mejor, err = None, 1e99
    for i in range(sketch.profiles.count):
        p = sketch.profiles.item(i)
        a = p.areaProperties().area * 100.0          # cm² -> mm²
        if abs(a - area_mm2) < err:
            mejor, err = p, abs(a - area_mm2)
    return mejor


def anillo(comp, r_in, r_out, z0, L, op=None, nombre=None):
    """Extruye un anillo (o disco si r_in = 0) entre z0 y z0 + L."""
    op = op or adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    sk = comp.sketches.add(comp.xYConstructionPlane)
    c0 = adsk.core.Point3D.create(0, 0, 0)
    sk.sketchCurves.sketchCircles.addByCenterRadius(c0, cm(r_out))
    if r_in > 0:
        sk.sketchCurves.sketchCircles.addByCenterRadius(c0, cm(r_in))
    prof = perfil_por_area(sk, math.pi * (r_out**2 - r_in**2))
    ext = comp.features.extrudeFeatures
    inp = ext.createInput(prof, op)
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(_val(z0))
    inp.setDistanceExtent(False, _val(L))
    f = ext.add(inp)
    if nombre and op == adsk.fusion.FeatureOperations.NewBodyFeatureOperation:
        f.bodies.item(0).name = nombre
    return f


def revolucion(comp, pts, nombre):
    """Gira 360° un contorno (r, z) alrededor del eje Z."""
    sk = comp.sketches.add(comp.xZConstructionPlane)
    P = [sk.modelToSketchSpace(adsk.core.Point3D.create(cm(r), 0, cm(z))) for r, z in pts]
    lineas = sk.sketchCurves.sketchLines
    for i in range(len(P)):
        lineas.addByTwoPoints(P[i], P[(i + 1) % len(P)])
    prof = sk.profiles.item(0)
    rev = comp.features.revolveFeatures
    inp = rev.createInput(prof, comp.zConstructionAxis, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    inp.setAngleExtent(False, adsk.core.ValueInput.createByString("360 deg"))
    f = rev.add(inp)
    f.bodies.item(0).name = nombre
    return f


def agujeros_radiales(comp, z, r_desde, largo, d, n):
    """Agujero radial de diámetro d en z, de r_desde a r_desde + largo, repetido n veces."""
    sk = comp.sketches.add(comp.yZConstructionPlane)
    c = sk.modelToSketchSpace(adsk.core.Point3D.create(0, 0, cm(z)))
    sk.sketchCurves.sketchCircles.addByCenterRadius(c, cm(d / 2))
    prof = sk.profiles.item(0)
    ext = comp.features.extrudeFeatures
    inp = ext.createInput(prof, adsk.fusion.FeatureOperations.CutFeatureOperation)
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(_val(r_desde))
    inp.setDistanceExtent(False, _val(largo))
    corte = ext.add(inp)
    patron(comp, corte, n)


def patron(comp, feature, n):
    objs = adsk.core.ObjectCollection.create()
    objs.add(feature)
    pat = comp.features.circularPatternFeatures
    inp = pat.createInput(objs, comp.zConstructionAxis)
    inp.quantity = adsk.core.ValueInput.createByReal(n)
    inp.totalAngle = adsk.core.ValueInput.createByString("360 deg")
    inp.isSymmetric = False
    return pat.add(inp)


def ranura_oring(comp, z_centro, r_fondo, r_ext):
    """Ranura rectangular de 2.4 mm de ancho para un O-ring."""
    anillo(comp, r_fondo, r_ext + 0.01, z_centro - 1.2, 2.4,
           op=adsk.fusion.FeatureOperations.CutFeatureOperation)


def material(comp, texto):
    """Asigna el primer material de la biblioteca de Fusion que contenga 'texto'."""
    app = adsk.core.Application.get()
    for i in range(app.materialLibraries.count):
        lib = app.materialLibraries.item(i)
        for j in range(lib.materials.count):
            mat = lib.materials.item(j)
            if texto.lower() in mat.name.lower():
                for k in range(comp.bRepBodies.count):
                    comp.bRepBodies.item(k).material = mat
                return mat.name
    return None


def construir(design, ej, tobera):
    m = medidas(ej)
    root = design.rootComponent
    root.name = f"Motor ATLAS X - {m['nombre']} - tobera {tobera}"
    informe = []

    # Tubo
    tubo = nuevo_componente(root, f"Tubo {m['De']:.1f} x {m['t']:.2f} mm")
    anillo(tubo, m["Ri"], m["De"] / 2, 0, m["L_tubo"], nombre="Tubo")
    for z in (m["e_perno"], m["L_tubo"] - m["e_perno"]):
        agujeros_radiales(tubo, z, m["Ri"] - 1, m["t"] + 2, m["d_perno"], m["n_pernos"])
    informe.append(("Tubo", material(tubo, "304" if m["tubo"] == "acero" else "6061")))

    # Liner
    z_cam = m["L_tapa"] + m["L_extra"] / 2
    liner = nuevo_componente(root, f"Liner {m['e_liner']:.2f} mm")
    anillo(liner, m["D"] / 2 + m["delta"], m["Ri"], z_cam, m["L_grano"], nombre="Liner")

    # Granos
    granos = nuevo_componente(root, f"Granos {m['grano']}")
    if m["grano"] == "BATES":
        for i in range(m["N"]):
            z = z_cam + i * (m["L0"] + m["sep"])
            anillo(granos, m["d0"] / 2, m["D"] / 2, z, m["L0"], nombre=f"Segmento {i + 1}")
    else:
        anillo(granos, 0, m["D"] / 2, z_cam, m["L_grano"], nombre="Grano Finocyl")
        anillo(granos, 0, m["r_c"], z_cam, m["L_grano"], op=adsk.fusion.FeatureOperations.CutFeatureOperation)
        sk = granos.sketches.add(granos.xYConstructionPlane)
        p1 = adsk.core.Point3D.create(cm(m["r_c"] - 1), cm(-m["w_f"] / 2), 0)
        p2 = adsk.core.Point3D.create(cm(m["R_f"]), cm(m["w_f"] / 2), 0)
        sk.sketchCurves.sketchLines.addTwoPointRectangle(p1, p2)
        ext = granos.features.extrudeFeatures
        inp = ext.createInput(sk.profiles.item(0), adsk.fusion.FeatureOperations.CutFeatureOperation)
        inp.startExtent = adsk.fusion.OffsetStartDefinition.create(_val(z_cam))
        inp.setDistanceExtent(False, _val(m["L_grano"]))
        aleta = ext.add(inp)
        patron(granos, aleta, m["n_f"])

    # Tapa delantera
    tapa = nuevo_componente(root, "Tapa delantera")
    anillo(tapa, 0, m["Ri"], 0, m["L_tapa"], nombre="Tapa delantera")
    anillo(tapa, 0, 0.7 * m["Ri"], 0, 12.0, op=adsk.fusion.FeatureOperations.CutFeatureOperation)
    agujeros_radiales(tapa, m["e_perno"], m["Ri"] - m["prof_rosca"], m["prof_rosca"] + 0.5,
                      4.2, m["n_pernos"])                       # broca para rosca M5
    ranura_oring(tapa, 19.0, m["Ri"] - 1.8, m["Ri"])
    informe.append(("Tapa", material(tapa, "6061")))

    # Tobera
    tob = nuevo_componente(root, f"Tobera {tobera}")
    if tobera == "A":
        revolucion(tob, perfil_tobera_A(m), "Tobera de acero")
        informe.append(("Tobera", material(tob, "steel")))
    else:
        g, a = perfiles_tobera_B(m)
        revolucion(tob, a, "Cuerpo de aluminio")
        revolucion(tob, g, "Inserto de grafito")
        informe.append(("Tobera", material(tob, "6061")))
    z_p = m["L_tubo"] - m["e_perno"]
    agujeros_radiales(tob, z_p, m["Ri"] - m["prof_rosca"], m["prof_rosca"] + 0.5, 4.2, m["n_pernos"])
    ranura_oring(tob, m["L_tubo"] - 19.0, m["Ri"] - 1.8, m["Ri"])

    return m, informe


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        ej, cancel = ui.inputBox("Ejemplo a modelar:\n1 = BATES + acero 304\n2 = BATES + aluminio 6061-T6\n"
                                 "3 = Finocyl + acero 304", "Motor ATLAS X", "2")
        if cancel or ej.strip() not in EJEMPLOS:
            return
        tob, cancel = ui.inputBox("Tobera:\nA = acero de una pieza\nB = aluminio + inserto de grafito",
                                  "Motor ATLAS X", "B")
        tob = tob.strip().upper()
        if cancel or tob not in ("A", "B"):
            return
        doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        design = adsk.fusion.Design.cast(app.activeProduct)
        design.designType = adsk.fusion.DesignTypes.ParametricDesignType
        m, informe = construir(design, ej.strip(), tob)

        est = masas_estimadas(m, tob)
        vol_grano = 0.0
        root = design.rootComponent
        for i in range(root.occurrences.count):
            c = root.occurrences.item(i).component
            if c.name.startswith("Granos"):
                for k in range(c.bRepBodies.count):
                    vol_grano += c.bRepBodies.item(k).volume * 1000.0      # cm³ -> mm³
        mats = "\n".join(f"  {p}: {n or 'sin material (asignar a mano)'}" for p, n in informe)
        tob_txt = ", ".join(f"{k} {v:.3f} kg" for k, v in est["tobera"].items())
        ui.messageBox(
            f"{m['nombre']}, tobera {tob}\n\n"
            f"Tubo: {m['De']:.1f} x {m['t']:.2f} mm, largo {m['L_tubo']:.0f} mm, D_i {m['Di']:.2f} mm\n"
            f"Liner: {m['e_liner']:.2f} mm   Pernos M5 por tapa: {m['n_pernos']}\n"
            f"Tobera: garganta {m['d_t']:.1f} mm, salida {2*m['re']:.1f} mm\n\n"
            f"Volumen de propelente en el modelo: {vol_grano/1000:.1f} cm³ "
            f"(guía: 1024.7 cm³) -> {vol_grano*1e-9*RHO['knsb']:.3f} kg de KNSB\n\n"
            f"Masas estimadas con fórmulas (para comparar con Inspeccionar → Propiedades):\n"
            f"  tubo {est['tubo']:.2f} kg, liner {est['liner']:.2f} kg, tapa {est['tapa']:.2f} kg, tobera: {tob_txt}\n\n"
            f"Materiales asignados:\n{mats}\n\n"
            "Los granos y el liner quedan sin material: KNSB (1749 kg/m³) y cartón fenólico "
            "no están en la biblioteca de Fusion.",
            "Motor ATLAS X")
    except Exception:
        if ui:
            ui.messageBox("Error:\n{}".format(traceback.format_exc()))
