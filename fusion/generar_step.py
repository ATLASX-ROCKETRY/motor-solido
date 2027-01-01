"""Genera archivos STEP del motor con CadQuery, con la misma geometría del
script de Fusion (fusion/motor_atlas/motor_atlas.py).

Sirve para revisar el modelo sin Fusion y como respaldo: los STEP se importan
en Fusion con Archivo → Abrir (o Cargar en el panel de datos).

Uso:  pip install cadquery
      python3 fusion/generar_step.py            (crea fusion/step/*.step)
"""
import math
import os
import sys

import cadquery as cq

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "motor_atlas"))
import motor_atlas as M   # noqa: E402

SALIDA = os.path.join(os.path.dirname(__file__), "step")


def anillo(r_in, r_out, z0, L):
    s = cq.Workplane("XY").workplane(offset=z0).circle(r_out)
    if r_in > 0:
        s = s.circle(r_in)
    return s.extrude(L)


def revolucion(pts):
    # contorno (r, z) en el plano XZ, girado alrededor del eje Z
    return cq.Workplane("XZ").polyline([(r, z) for r, z in pts]).close().revolve(360, (0, 0, 0), (0, 1, 0))


def agujeros(cuerpo, z, r_desde, largo, d, n):
    for i in range(n):
        ang = 360.0 * i / n
        cil = (cq.Workplane("YZ").workplane(offset=r_desde).center(0, z).circle(d / 2).extrude(largo)
               .rotate((0, 0, 0), (0, 0, 1), ang))
        cuerpo = cuerpo.cut(cil)
    return cuerpo


def ranura(cuerpo, z_c, r_fondo, r_ext):
    return cuerpo.cut(anillo(r_fondo, r_ext + 0.01, z_c - 1.2, 2.4))


def construir(ej, tobera):
    m = M.medidas(ej)
    piezas = {}
    tubo = anillo(m["Ri"], m["De"] / 2, 0, m["L_tubo"])
    for z in (m["e_perno"], m["L_tubo"] - m["e_perno"]):
        tubo = agujeros(tubo, z, m["Ri"] - 1, m["t"] + 2, m["d_perno"], m["n_pernos"])
    piezas["tubo"] = tubo
    z_cam = m["L_tapa"] + m["L_extra"] / 2
    piezas["liner"] = anillo(m["D"] / 2 + m["delta"], m["Ri"], z_cam, m["L_grano"])
    if m["grano"] == "BATES":
        g = None
        for i in range(m["N"]):
            s = anillo(m["d0"] / 2, m["D"] / 2, z_cam + i * (m["L0"] + m["sep"]), m["L0"])
            g = s if g is None else g.union(s)
    else:
        g = anillo(0, m["D"] / 2, z_cam, m["L_grano"]).cut(anillo(0, m["r_c"], z_cam, m["L_grano"]))
        for i in range(m["n_f"]):
            aleta = (cq.Workplane("XY").workplane(offset=z_cam)
                     .center((m["r_c"] - 1 + m["R_f"]) / 2, 0)
                     .rect(m["R_f"] - m["r_c"] + 1, m["w_f"]).extrude(m["L_grano"])
                     .rotate((0, 0, 0), (0, 0, 1), 360.0 * i / m["n_f"]))
            g = g.cut(aleta)
    piezas["granos"] = g
    tapa = anillo(0, m["Ri"], 0, m["L_tapa"]).cut(anillo(0, 0.7 * m["Ri"], 0, 12.0))
    tapa = agujeros(tapa, m["e_perno"], m["Ri"] - m["prof_rosca"], m["prof_rosca"] + 0.5, 4.2, m["n_pernos"])
    piezas["tapa"] = ranura(tapa, 19.0, m["Ri"] - 1.8, m["Ri"])
    z_p = m["L_tubo"] - m["e_perno"]
    if tobera == "A":
        t = revolucion(M.perfil_tobera_A(m))
        t = agujeros(t, z_p, m["Ri"] - m["prof_rosca"], m["prof_rosca"] + 0.5, 4.2, m["n_pernos"])
        piezas["tobera_acero"] = ranura(t, m["L_tubo"] - 19.0, m["Ri"] - 1.8, m["Ri"])
    else:
        gr, al = M.perfiles_tobera_B(m)
        a = revolucion(al)
        a = agujeros(a, z_p, m["Ri"] - m["prof_rosca"], m["prof_rosca"] + 0.5, 4.2, m["n_pernos"])
        piezas["tobera_aluminio"] = ranura(a, m["L_tubo"] - 19.0, m["Ri"] - 1.8, m["Ri"])
        piezas["tobera_grafito"] = revolucion(gr)
    return m, piezas


COLORES = {"tubo": (0.75, 0.75, 0.78), "liner": (0.65, 0.5, 0.3), "granos": (0.95, 0.85, 0.6),
           "tapa": (0.6, 0.65, 0.75), "tobera_acero": (0.45, 0.45, 0.48),
           "tobera_aluminio": (0.6, 0.65, 0.75), "tobera_grafito": (0.15, 0.15, 0.15)}

if __name__ == "__main__":
    os.makedirs(SALIDA, exist_ok=True)
    for ej, tob in (("1", "B"), ("2", "B"), ("3", "B"), ("1", "A")):
        m, piezas = construir(ej, tob)
        ens = cq.Assembly(name=f"motor_ej{ej}_tobera{tob}")
        for nombre, p in piezas.items():
            ens.add(p, name=nombre, color=cq.Color(*COLORES[nombre]))
        ruta = os.path.join(SALIDA, f"motor_ejemplo{ej}_tobera{tob}.step")
        ens.save(ruta)
        vols = {k: p.val().Volume() for k, p in piezas.items()}
        print(f"Ejemplo {ej}, tobera {tob}: {ruta}")
        print("   volúmenes [cm³]: " + ", ".join(f"{k} {v/1000:.1f}" for k, v in vols.items()))
        print(f"   propelente: {vols['granos']/1000:.1f} cm³ -> {vols['granos']*1e-9*M.RHO['knsb']:.3f} kg")
