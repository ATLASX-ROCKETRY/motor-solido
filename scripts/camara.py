"""Modelo de cámara (pasos 13 a 16) para los granos de los ejemplos 1, 2 y 3.

Qué hace
--------
1. Paso 14: presión de equilibrio y tamaño de garganta (fórmulas cerradas).
2. Paso 15: presión en el tiempo con un volumen de control (simulación):

       V dP/dt = R T (rho_p r A_b - mdot_out) - P A_b r      (masa + gas ideal)
       r = a P^n                                               (Vieille, por tramos)
       mdot_out = P A_t / c*           si el flujo en la garganta es sónico
       dx/dt = r                                               (regresión)

   Cámara isotérmica a la temperatura de llama T. Se integra con el método de
   Euler en pasos de 10 µs desde la presión atmosférica hasta que la presión
   vuelve a la atmosférica.
3. Paso 16: empuje F = C_F P A_t y salida del riel con la curva de empuje real.

Los ejemplos 1 y 2 tienen el mismo grano BATES; el ejemplo 3 es el Finocyl.

Uso:  python3 scripts/camara.py            (tarda unos segundos)
"""
import math
import numpy as np
from comun import r_knsb, RHO_P, M0, G, G0, ISP
from ejemplo1_bates import MP, VP, TB, E_LINER, DELTA, S_SEP, geometria, k_para_N, area_quemado
from finocyl_geom import curva

# --- Paso 13: propiedades de la combustión (modelo termoquímico previo, provisionales) ---
C_EST = 893.0         # velocidad característica c* [m/s]
GAMMA = 1.135         # relación de calores específicos, mezcla bifásica [-]
T_C = 1634.0          # temperatura de llama [K]
GAM = math.sqrt(GAMMA) * (2 / (GAMMA + 1)) ** ((GAMMA + 1) / (2 * (GAMMA - 1)))
R_GAS = (C_EST * GAM) ** 2 / T_C      # constante del gas, despejada de c* [J/kg K]
C_F = ISP * G0 / C_EST                # coeficiente de empuje que reproduce I_sp = 104 s
P_ATM = 101325.0
P_DIS = 2.5e6         # presión de diseño, centro de la meseta [Pa]
L_PLENO = 0.020       # espacio libre en los extremos de la cámara [m]
L_EF = 3.2            # recorrido guiado en el riel [m]


def r_vieille(P):
    """Velocidad de regresión [m/s]; por debajo del primer tramo usa el primer tramo."""
    P_MPa = min(max(P / 1e6, 0.101), 10.67)
    return r_knsb(P_MPa)


def gasto_garganta(P, A_t):
    """Gasto por la garganta: sónico si P/P_atm supera la relación crítica."""
    crit = ((GAMMA + 1) / 2) ** (GAMMA / (GAMMA - 1))
    if P / P_ATM >= crit:
        return P * A_t / C_EST
    if P <= P_ATM:
        return 0.0
    pr = P_ATM / P
    rho = P / (R_GAS * T_C)
    u2 = 2 * GAMMA / (GAMMA - 1) * R_GAS * T_C * (1 - pr ** ((GAMMA - 1) / GAMMA))
    return A_t * rho * pr ** (1 / GAMMA) * math.sqrt(max(u2, 0.0))


# --- Granos: área de quemado y volumen de propelente en función de x ---
def grano_bates():
    w = r_knsb(2.5) * TB
    k = k_para_N(5, w)
    D, d0, L0, _ = geometria(k, w)
    N = 5
    def Ab(x):
        return area_quemado(D, d0, L0, N, x) if x < w else 0.0
    def Vprop(x):
        if x >= w:
            return 0.0
        d, L = d0 + 2 * x, L0 - 2 * x
        return N * math.pi / 4 * (D**2 - d**2) * L
    L_tot = N * L0 + (N - 1) * S_SEP
    return dict(nombre="BATES (ejemplos 1 y 2)", D=D, L=L_tot, Ab=Ab, Vprop=Vprop, w=w)


def grano_finocyl():
    D, r_c, n_f, w_f, R_f = 67.35e-3, 22e-3, 12, 4e-3, 25e-3
    xs, P, A, xmax, A0, At = curva(D, r_c, n_f, w_f, R_f, h=5e-5)
    L = VP / (At - A0)
    def Ab(x):
        return float(np.interp(x, xs, P * L, right=0.0)) if x < xmax else 0.0
    def Vprop(x):
        return float((At - np.interp(x, xs, A, right=At)) * L)
    return dict(nombre="Finocyl (ejemplo 3)", D=D, L=L, Ab=Ab, Vprop=Vprop, w=xmax)


def equilibrio(g):
    """Paso 14: área media de quemado, garganta y Kn para P_DIS."""
    xs = np.linspace(0, g["w"] * 0.999, 400)
    Abs = np.array([g["Ab"](x) for x in xs])
    frac_quemada = np.array([1 - g["Vprop"](x) / VP for x in xs])
    Ab_med = Abs[frac_quemada <= 0.90].mean()
    r = r_vieille(P_DIS)
    A_t = RHO_P * r * Ab_med * C_EST / P_DIS
    return dict(Ab_med=Ab_med, A_t=A_t, d_t=math.sqrt(4 * A_t / math.pi), Kn=Ab_med / A_t)


def simular(g, A_t, dt=1e-5):
    """Paso 15: presión en el tiempo con el volumen de control."""
    D_int = g["D"] + 2 * DELTA                    # interior del liner
    V_tubo = math.pi / 4 * D_int**2 * (g["L"] + L_PLENO)
    x, P, t = 0.0, P_ATM, 0.0
    hist = []
    while True:
        r = r_vieille(P)
        Ab = g["Ab"](x)
        V = V_tubo - g["Vprop"](x)
        m_gen = RHO_P * r * Ab
        m_out = gasto_garganta(P, A_t)
        dPdt = (R_GAS * T_C * (m_gen - m_out) - P * Ab * r) / V
        hist.append((t, P, Ab, m_out, C_F * P * A_t if P / P_ATM > 1.73 else m_out * ISP * G0))
        P = max(P + dPdt * dt, P_ATM)
        if Ab > 0:
            x += r * dt
        t += dt
        if Ab == 0 and P <= P_ATM * 1.01:
            break
        if t > 5:
            break
    return np.array(hist)


def salida_riel(h):
    """Paso 16: velocidad al salir del riel con la curva de empuje real (masa variable)."""
    t, F, mdot = h[:, 0], h[:, 4], h[:, 3]
    v = s = 0.0
    m = M0
    for i in range(1, len(t)):
        dt = t[i] - t[i - 1]
        a = max((F[i] / m) - G, 0.0) if s == 0 and F[i] < m * G else F[i] / m - G
        v = max(v + a * dt, 0.0)
        s += v * dt
        m -= mdot[i] * dt
        if s >= L_EF:
            return v, t[i]
    return v, t[-1]


if __name__ == "__main__":
    print(f"Paso 13: c*={C_EST} m/s  gamma={GAMMA}  T={T_C} K  Gamma={GAM:.4f}  R={R_GAS:.1f} J/kgK  "
          f"M={8314.46/R_GAS:.1f} kg/kmol  C_F={C_F:.3f}  P/Patm crítica={((GAMMA+1)/2)**(GAMMA/(GAMMA-1)):.2f}")
    print(f"Gasto de la misión m_p/t_b = {MP/TB:.3f} kg/s")
    for g in (grano_bates(), grano_finocyl()):
        e = equilibrio(g)
        print(f"\n=== {g['nombre']} ===")
        print(f"Paso 14: Ab_medio={e['Ab_med']*1e6:.0f} mm2  A_t={e['A_t']*1e6:.1f} mm2  d_t={e['d_t']*1e3:.2f} mm  Kn={e['Kn']:.0f}")
        d_t = round(e["d_t"] * 1e3, 1) * 1e-3          # garganta redondeada a 0.1 mm
        A_t = math.pi / 4 * d_t**2
        print(f"  garganta elegida d_t={d_t*1e3:.1f} mm  A_t={A_t*1e6:.1f} mm2")
        for dd in (-0.2e-3, 0.0, 0.2e-3):
            At2 = math.pi / 4 * (d_t + dd)**2
            Peq = (RHO_P * 7.852e-3 * (1e-6) ** -0.013 * e["Ab_med"] * C_EST / At2) ** (1 / (1 + 0.013))
            print(f"    d_t={(d_t+dd)*1e3:.1f} mm -> P_eq≈{Peq/1e6:.2f} MPa")
        h = simular(g, A_t)
        t, P, F = h[:, 0], h[:, 1], h[:, 4]
        I = np.trapezoid(F, t)
        en_uso = P > 1.5e6
        print(f"Paso 15 (simulado): P_max={P.max()/1e6:.3f} MPa  t(P_max)={t[P.argmax()]:.3f} s  "
              f"P media (P>1.5 MPa)={P[en_uso].mean()/1e6:.3f} MPa")
        print(f"  tiempo con P>1.5 MPa: {t[en_uso][0]:.3f} a {t[en_uso][-1]:.3f} s  ({t[en_uso][-1]-t[en_uso][0]:.3f} s)")
        print(f"  llega a 90 % de P_dis en {t[np.argmax(P>0.9*P_DIS)]*1e3:.1f} ms ; duración total {t[-1]:.3f} s")
        print(f"Paso 16: F_max={F.max():.0f} N  F media en P>1.5 MPa={F[en_uso].mean():.0f} N  impulso={I:.0f} N·s")
        v_r, t_r = salida_riel(h)
        print(f"  salida del riel: v={v_r:.1f} m/s en t={t_r:.3f} s")
        for tt in (0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 0.8, 1.0, 1.1, 1.15, 1.2, 1.3, 1.4):
            i = min(np.searchsorted(t, tt), len(t) - 1)
            print(f"    t={tt:5.2f} s  P={P[i]/1e6:6.3f} MPa  F={F[i]:6.0f} N")
