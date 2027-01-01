"""Ejemplo 3: grano Finocyl + carcasa de acero AISI 304 (pasos 6, F1 a F8 y 12).

Usa la misión común de 100 mm y el mismo diámetro de grano que los ejemplos 1
y 2 (D = 67.35 mm), para comparar solo la forma del núcleo.

Qué se calcula
--------------
El área de quemado del Finocyl no tiene fórmula cerrada. Se obtiene con el
campo de distancias de scripts/finocyl_geom.py (principio de Huygens), que es
un cálculo geométrico numérico, no una simulación del motor.

Búsqueda: se prueban combinaciones de número de aletas, ancho, radio del
núcleo y radio de la punta de aleta, y se conserva la más neutra que cumple:
  - flujo másico G ≤ 1400 kg/m²s (con r de la meseta),
  - 95 % del propelente quemado en 1.14 s ± 5 % (tiempo de la misión).

Uso:  python3 scripts/ejemplo3_finocyl.py      (tarda unos 30 s)
"""
import math
import numpy as np
from comun import r_knsb, RHO_P, M0, M_RESTO
from ejemplo1_bates import MP, VP, TB, E_LINER, DELTA
from finocyl_geom import curva

D = 67.35e-3          # diámetro del grano, igual a los ejemplos 1 y 2 [m]
ZETA = 0.40           # acero 304, igual al ejemplo 1
G_MAX = 1400.0
TOL_TB = 0.05         # tolerancia sobre el tiempo de combustión
PARED = 3.0e-3        # pared del tubo supuesta hasta la etapa de carcasa [m]
R = r_knsb(2.5)       # velocidad de regresión en la meseta [m/s]


def evaluar(r_c, n_f, w_f, R_f, h=2e-4):
    xs, P, A, xmax, A0, At = curva(D, r_c, n_f, w_f, R_f, h)
    A_prop = At - A0
    L = VP / A_prop
    frac = (A - A0) / A_prop
    Ab = P * L
    sel = (frac <= 0.90)
    Abs = Ab[sel][1:]
    x95 = xs[np.searchsorted(frac, 0.95)]
    return dict(var=(Abs.max() - Abs.min()) / Abs.min(), L=L, A0=A0, A_prop=A_prop, xmax=xmax,
                t95=x95 / R, tmax=xmax / R, Abmax=Abs.max(), Abmed=Abs.mean(),
                G=RHO_P * R * Abs.max() / A0, carga=A_prop / (math.pi / 4 * D**2),
                xs=xs, Ab=Ab, frac=frac)


def buscar():
    res = []
    for n_f in (4, 6, 8, 10, 12):
        for w_f in (3e-3, 4e-3, 5e-3, 6e-3):
            for r_c in np.arange(10e-3, 27e-3, 1e-3):
                for R_f in np.arange(r_c + 2e-3, D / 2 - 3e-3, 1e-3):
                    if n_f * w_f > 2 * math.pi * r_c * 0.8:
                        continue
                    m = evaluar(r_c, n_f, w_f, R_f)
                    if m["G"] <= G_MAX and abs(m["t95"] / TB - 1) <= TOL_TB:
                        res.append((m["var"], n_f, w_f, r_c, R_f, m))
    res.sort(key=lambda c: c[0])
    return res


if __name__ == "__main__":
    print(f"Misión: m_p={MP:.3f} kg  V_p={VP*1e6:.1f} cm3  t_b={TB:.3f} s  r={R*1e3:.3f} mm/s  D={D*1e3:.2f} mm")
    m_motor = MP / ZETA
    print(f"Paso 6 (igual al ejemplo 1): motor {m_motor:.2f} kg, estructura {m_motor-MP:.2f} kg, "
          f"margen {M0-m_motor-M_RESTO:+.2f} kg")

    res = buscar()
    print(f"\nCombinaciones que cumplen G y t_95: {len(res)}. Las 8 más neutras:")
    print(" var%  n_f  w_f  r_c  R_f    L    t95   tmax   G    carga")
    for var, n_f, w_f, r_c, R_f, m in res[:8]:
        print(f" {var*100:4.1f}  {n_f:3d}  {w_f*1e3:3.0f}  {r_c*1e3:3.0f}  {R_f*1e3:3.0f}  {m['L']*1e3:5.0f}  "
              f"{m['t95']:.2f}  {m['tmax']:.2f}  {m['G']:4.0f}  {m['carga']*100:3.0f} %")

    var, n_f, w_f, r_c, R_f, _ = res[0]
    m = evaluar(r_c, n_f, w_f, R_f, h=5e-5)
    print(f"\nElegido: n_f={n_f} w_f={w_f*1e3:.0f} mm r_c={r_c*1e3:.0f} mm R_f={R_f*1e3:.0f} mm "
          f"(aleta de {(R_f-r_c)*1e3:.0f} mm)")
    print(f"  A_port0={m['A0']*1e6:.0f} mm2  A_prop={m['A_prop']*1e6:.0f} mm2  carga={m['carga']*100:.1f} %")
    print(f"  L={m['L']*1e3:.0f} mm  L/D={m['L']/D:.1f}  web punta={(D/2-R_f)*1e3:.2f} mm  web cilindro={(D/2-r_c)*1e3:.2f} mm")
    print(f"  x_max={m['xmax']*1e3:.2f} mm  t95={m['t95']:.3f} s  tmax={m['tmax']:.3f} s")
    print(f"  variación 0-90 %={m['var']*100:.1f} %  Ab_max={m['Abmax']*1e6:.0f}  Ab_medio={m['Abmed']*1e6:.0f} mm2  G={m['G']:.0f}")
    print(f"  gasto: rho*r*Ab_medio={RHO_P*R*m['Abmed']:.3f} kg/s  m_p/t_b={MP/TB:.3f} kg/s")
    print("  curva (fracción quemada, x, Ab):")
    for f in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98):
        i = max(min(int(np.searchsorted(m["frac"], f)), len(m["xs"]) - 2), 1)
        print(f"    {f:4.2f}  x={m['xs'][i]*1e3:5.2f} mm  Ab={m['Ab'][i]*1e6:7.0f} mm2")
    D_int = D + 2 * E_LINER + 2 * DELTA
    print(f"\nPaso 12: D_int={D_int*1e3:.1f} mm  exterior con pared de 3 mm ≈ {(D_int+2*PARED)*1e3:.1f} mm  largo grano={m['L']*1e3:.0f} mm")
    print(f"BATES (ejemplos 1 y 2): largo 637 mm, carga 45 %")
