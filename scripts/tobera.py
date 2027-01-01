"""Tobera (pasos 22 a 25): expansión, coeficiente de empuje, perfil, material y masa.

Todas las cuentas son fórmulas cerradas de flujo isentrópico 1D con gamma
constante; no hay simulación.

Uso:  python3 scripts/tobera.py
"""
import math
from comun import M0, M_RESTO, G0
from ejemplo1_bates import MP
from camara import C_EST, GAMMA as g, C_F as C_F_MISION
import carcasa as cc

P_C = 2.5e6               # presión de cámara de diseño [Pa]
P_0 = 101325.0            # nivel del mar
P_1000 = 89876.0          # atmósfera estándar a 1000 m
D_T = 26.7e-3             # garganta (paso 14)
EPS = 4.0                 # relación de áreas elegida
ALFA_DIV = 15.0           # semiángulo de la divergente [°]
ALFA_CONV = 45.0          # semiángulo de la convergente [°]
RHO_GRAF = 1800.0
RHO_AL = 2700.0
RHO_ACERO = 7850.0


def eps_de_pr(pr):
    Me = math.sqrt(2 / (g - 1) * (pr ** (-(g - 1) / g) - 1))
    return (1 / Me) * ((2 / (g + 1)) * (1 + (g - 1) / 2 * Me**2)) ** ((g + 1) / (2 * (g - 1))), Me


def pr_de_eps(eps):
    lo, hi = 1e-5, 0.5
    for _ in range(200):
        m = math.sqrt(lo * hi)
        if eps_de_pr(m)[0] > eps:
            lo = m
        else:
            hi = m
    return m


def c_f(eps, pc, pa):
    pr = pr_de_eps(eps)
    mom = math.sqrt(2 * g * g / (g - 1) * (2 / (g + 1)) ** ((g + 1) / (g - 1)) * (1 - pr ** ((g - 1) / g)))
    return mom + (pr - pa / pc) * eps, pr


def tronco(R1, R2, L):
    return math.pi * L / 3 * (R1**2 + R1 * R2 + R2**2)


def geometria(D_i, eps=EPS):
    rt = D_T / 2
    re = rt * math.sqrt(eps)
    R_ent = D_i / 2 - 3e-3                        # entrada de la convergente (escalón de 3 mm)
    L_conv = (R_ent - rt) / math.tan(math.radians(ALFA_CONV))
    L_div = (re - rt) / math.tan(math.radians(ALFA_DIV))
    return rt, re, R_ent, L_conv, L_div


def masa_acero(D_i, eps=EPS):
    """Opción A: pieza única de acero al carbono."""
    rt, re, R_ent, L_conv, L_div = geometria(D_i, eps)
    L_tap, L_gar, pared = 0.025, 0.002, 4e-3
    V_tap = tronco(D_i / 2, D_i / 2, L_tap) - tronco(R_ent, R_ent, L_tap - L_conv) - tronco(R_ent, rt, L_conv)
    V_gar = tronco(rt + 6e-3, rt + 6e-3, L_gar) - tronco(rt, rt, L_gar)
    V_div = tronco(rt + pared, re + pared, L_div) - tronco(rt, re, L_div)
    return RHO_ACERO * (V_tap + V_gar + V_div)


def masa_grafito(D_i, eps=EPS):
    """Opción B: cuerpo de aluminio 6061 + inserto de grafito.
    El grafito cubre toda la zona de gas rápido: el final de la convergente
    (donde el radio es menor que r_t + 8 mm), la garganta y toda la divergente,
    con pared de 8 mm en la garganta y 5 mm en la divergente. El aluminio forma
    el tapón (con la entrada de la convergente) y una camisa de 3 mm sobre la divergente."""
    rt, re, R_ent, L_conv, L_div = geometria(D_i, eps)
    tan_c = math.tan(math.radians(ALFA_CONV))
    R_ins = rt + 8e-3
    L_cg = (R_ins - rt) / tan_c                   # tramo de la convergente dentro del grafito
    L_gar = 0.002
    # grafito: bloque de radio R_ins sobre la convergente final y la garganta, y divergente de 5 mm
    V_g = (tronco(R_ins, R_ins, L_cg + L_gar) - tronco(R_ins, rt, L_cg) - tronco(rt, rt, L_gar)
           + tronco(rt + 5e-3, re + 5e-3, L_div) - tronco(rt, re, L_div))
    # aluminio: tapón de 25 mm con la entrada de la convergente y alojamiento del inserto
    L_tap = 0.025
    L_ca = L_conv - L_cg                          # tramo de la convergente en aluminio
    V_tap = (tronco(D_i / 2, D_i / 2, L_tap)
             - tronco(R_ent, R_ent, max(L_tap - L_conv - L_gar, 0))
             - tronco(R_ent, R_ins, L_ca)
             - tronco(R_ins, R_ins, L_cg + L_gar))
    V_cam = tronco(rt + 8e-3, re + 8e-3, L_div) - tronco(rt + 5e-3, re + 5e-3, L_div)
    return RHO_GRAF * V_g, RHO_AL * (V_tap + V_cam)


if __name__ == "__main__":
    print("Paso 22: expansión óptima")
    for pa, lab in ((P_0, "nivel del mar"), (P_1000, "1000 m")):
        e, Me = eps_de_pr(pa / P_C)
        print(f"   {lab}: eps_opt={e:.2f}  Mach de salida={Me:.2f}")
    print("   eps   C_F(0 m)  C_F(1000 m)  p_e [kPa]  d_e [mm]  L_div 15° [mm]")
    for eps in (2, 3, 4, 4.64, 5, 6, 8):
        c0, pr = c_f(eps, P_C, P_0)
        c1, _ = c_f(eps, P_C, P_1000)
        de = D_T * math.sqrt(eps)
        print(f"   {eps:4.2f}  {c0:.4f}    {c1:.4f}      {pr*P_C/1e3:5.0f}     {de*1e3:5.1f}    {(de-D_T)/2/math.tan(math.radians(15))*1e3:5.1f}")

    c0, pr = c_f(EPS, P_C, P_0)
    lam = (1 + math.cos(math.radians(ALFA_DIV))) / 2
    print(f"\nPaso 23: eps={EPS}  C_F ideal={c0:.4f}  lambda({ALFA_DIV:.0f}°)={lam:.4f}  C_F con divergencia={c0*lam:.4f}")
    print(f"   Isp ideal={C_EST*c0/G0:.1f} s  con divergencia={C_EST*c0*lam/G0:.1f} s  "
          f"C_F de la misión={C_F_MISION:.3f} -> eficiencia implícita={C_F_MISION/(c0*lam):.3f}")
    for pc in (2.0e6, 2.5e6, 3.0e6):
        print(f"   P_c={pc/1e6:.1f} MPa: C_F ideal={c_f(EPS, pc, P_0)[0]:.4f}")
    for ang in (12, 15, 18):
        print(f"   semiángulo {ang}°: lambda={(1+math.cos(math.radians(ang)))/2:.4f}")

    print("\nPaso 24: perfil y erosión")
    for nombre, D_i in (("acero (D_i 73.72)", 73.72e-3), ("aluminio (D_i 69.84)", 69.84e-3)):
        rt, re, R_ent, Lc, Ld = geometria(D_i)
        print(f"   {nombre}: d_t={2*rt*1e3:.1f}  d_e={2*re*1e3:.1f}  entrada={2*R_ent*1e3:.1f} mm  "
              f"L_conv={Lc*1e3:.1f}  L_div={Ld*1e3:.1f}  largo total≈{(0.025+0.002+Ld)*1e3:.0f} mm")
    for dd in (0.25e-3, 0.5e-3, 1.0e-3):
        ratio = (D_T / (D_T + dd)) ** (2 / (1 + 0.013))
        print(f"   garganta +{dd*1e3:.2f} mm -> presión x{ratio:.3f} ({2.5*ratio:.2f} MPa)")

    print("\nPaso 25: masa y fracción de propelente")
    casos = (("Ej. 1 BATES+acero", 73.72e-3, 3.16, 0.687),
             ("Ej. 3 Finocyl+acero", 73.72e-3, 2.86, 0.687),
             ("Ej. 2 BATES+aluminio", 69.84e-3, 2.43, 0.618))
    for nombre, D_i, estr_carcasa, tob_carcasa in casos:
        mA = masa_acero(D_i)
        mg, mal = masa_grafito(D_i)
        for op, mt in (("A acero", mA), ("B grafito+Al", mg + mal)):
            estr = estr_carcasa - tob_carcasa + mt
            z = MP / (MP + estr)
            print(f"   {nombre:22s} {op:13s}: tobera={mt:.3f} kg"
                  + (f" (grafito {mg:.3f} + Al {mal:.3f})" if op.startswith("B") else "")
                  + f"  estructura={estr:.2f}  zeta={z:.3f}  margen={M0-MP-estr-M_RESTO:+.2f} kg")
    At = math.pi / 4 * D_T**2
    for D_i in (73.72e-3, 69.84e-3):
        Ai = math.pi / 4 * D_i**2
        print(f"   fuerza de presión sobre la tobera (D_i {D_i*1e3:.2f}): {cc.P_MEOP*(Ai-At)/1e3:.2f} kN "
              f"(los pernos se calcularon con {cc.P_MEOP*Ai/1e3:.2f} kN)")
