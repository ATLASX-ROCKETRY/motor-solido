"""Etapa de carcasa (pasos 17 a 21): pared del tubo, retención de tapas,
tapa delantera, masa del motor y fracción de propelente real.

Todas las cuentas son fórmulas cerradas; no hay simulación. La presión viene
del modelo de cámara (scripts/camara.py, paso 15, simulado).

Uso:  python3 scripts/carcasa.py
"""
import math
from comun import M0, M_RESTO
from ejemplo1_bates import MP

# --- Paso 17: presión y factor de seguridad ---
P_MAX_SIM = 2.553e6          # máximo simulado (Finocyl), paso 15 [Pa]
P_MEOP = 3.0e6               # presión máxima de operación esperada, redondeada [Pa]
FS = 2.0                     # factor de seguridad sobre el límite elástico
P_HIDRO = 1.5 * P_MEOP       # prueba hidrostática

# --- Materiales (valores de catálogo, por verificar con el certificado) ---
MAT = {
    "acero": dict(nombre="Acero AISI 304", sy=205e6, su=515e6, rho=8000.0),
    "al":    dict(nombre="Aluminio 6061-T6", sy=276e6, su=310e6, rho=2700.0,
                  sy_150=214e6),          # a ~150 °C, valor de referencia
}
OD = 76.2e-3                 # tubo comercial de 3" de diámetro exterior
ESPESORES = {                # espesores de pared comerciales típicos (BWG / fracción de pulgada)
    "acero": [1.24e-3, 1.65e-3, 2.11e-3, 3.05e-3],
    "al":    [1.65e-3, 2.11e-3, 3.18e-3],
}
D_GRANO = 67.35e-3
DELTA = 0.25e-3

# --- Pernos radiales (paso 19) ---
D_PERNO = 5e-3               # M5
A_PERNO = 14.2e-6            # área resistente a tracción de M5 [m2]
SU_PERNO = 700e6             # acero inoxidable A2-70
E_BORDE = 2 * D_PERNO        # distancia del centro del agujero al borde del tubo

# --- Largo de tubo (paso 20) ---
L_GRANO = {"BATES": 0.637, "Finocyl": 0.540}
L_TAPA = 0.025               # largo de cada tapa dentro del tubo
L_EXTRA = 0.010              # holguras y junta

RHO_LINER = 1100.0           # cartón fenólico / papel kraft con resina (aprox.)
RHO_AL = 2700.0
RHO_ACERO_TOB = 7850.0       # acero al carbono para la tobera


def pared_minima(sy, D_i):
    return FS * P_MEOP * D_i / (2 * sy)


def pernos(t, mat, D_i):
    F = P_MEOP * math.pi / 4 * D_i**2
    c_corte = 0.6 * SU_PERNO * A_PERNO                   # corte del perno
    c_apoyo = 1.4 * mat["sy"] * D_PERNO * t              # aplastamiento de la pared
    c_desg = 2 * (E_BORDE - D_PERNO / 2) * t * 0.6 * mat["su"]   # desgarro hacia el borde
    c = min(c_corte, c_apoyo, c_desg)
    n = max(math.ceil(FS * F / c), 6)    # al menos 6 pernos, para repartir la carga
    return F, c_corte, c_apoyo, c_desg, n


def tapa_plana(sy, a):
    """Placa circular simplemente apoyada con presión uniforme."""
    nu = 0.33
    return math.sqrt(3 * (3 + nu) * P_MEOP * a**2 / (8 * sy / FS))


def tobera():
    """Masa aproximada de una tobera de acero al carbono (diseño pendiente)."""
    g = 1.135
    pe_pc = 0.101325 / 2.5
    # relación de áreas para expansión óptima
    Me = math.sqrt(2 / (g - 1) * (pe_pc ** (-(g - 1) / g) - 1))
    eps = (1 / Me) * ((2 / (g + 1)) * (1 + (g - 1) / 2 * Me**2)) ** ((g + 1) / (2 * (g - 1)))
    d_t = 26.7e-3
    d_e = d_t * math.sqrt(eps)
    return eps, d_e


def masa_tobera(D_i, d_t, d_e):
    """Tobera de acero al carbono, pieza de revolución (diseño pendiente):
    tapón de 25 mm que aloja la convergente a 45°, garganta de 3 mm de largo
    y divergente a 15° con pared de 4 mm."""
    def tronco(R1, R2, L):
        return math.pi * L / 3 * (R1**2 + R1 * R2 + R2**2)
    R, rt, re = D_i / 2, d_t / 2, d_e / 2
    L_tap, L_gar, pared = 0.025, 0.003, 4e-3
    L_conv = (R - 3e-3 - rt) / math.tan(math.radians(45))
    L_div = (re - rt) / math.tan(math.radians(15))
    V_tap = tronco(R, R, L_tap) - tronco(R - 3e-3, R - 3e-3, L_tap - L_conv) - tronco(R - 3e-3, rt, L_conv)
    V_gar = tronco(rt + 6e-3, rt + 6e-3, L_gar) - tronco(rt, rt, L_gar)
    V_div = tronco(rt + pared, re + pared, L_div) - tronco(rt, re, L_div)
    return RHO_ACERO_TOB * (V_tap + V_gar + V_div), L_conv, L_div


if __name__ == "__main__":
    print(f"Paso 17: P_max simulada={P_MAX_SIM/1e6:.2f} MPa  MEOP={P_MEOP/1e6:.1f} MPa  "
          f"FS={FS}  P_diseño={FS*P_MEOP/1e6:.1f} MPa  prueba hidrostática={P_HIDRO/1e6:.1f} MPa")
    D_i0 = D_GRANO + 2 * 1.0e-3 + 2 * DELTA
    print(f"\nPaso 18: pared mínima por presión con D_i={D_i0*1e3:.2f} mm")
    for k, m in MAT.items():
        print(f"   {m['nombre']}: sy={m['sy']/1e6:.0f} MPa -> t_min={pared_minima(m['sy'], D_i0)*1e3:.2f} mm")
        if "sy_150" in m:
            print(f"      a 150 °C: sy={m['sy_150']/1e6:.0f} MPa -> t_min={pared_minima(m['sy_150'], D_i0)*1e3:.2f} mm")

    eps, d_e = tobera()
    print(f"\nTobera (estimación): eps={eps:.2f}  d_e={d_e*1e3:.1f} mm")

    print("\nPasos 18-21: tubos comerciales de 76.2 mm")
    for k, m in MAT.items():
        for t in ESPESORES[k]:
            D_i = OD - 2 * t
            e_liner = (D_i - D_GRANO - 2 * DELTA) / 2
            sy_uso = m.get("sy_150", m["sy"])
            P_fl = 2 * sy_uso * t / D_i
            P_rot = 2 * m["su"] * t / D_i
            F, cc, ca, cd, n = pernos(t, m, D_i)
            paso_perno = math.pi * D_i / n
            t_tapa = tapa_plana(MAT["al"]["sy"], D_i / 2)
            m_tapa = RHO_AL * math.pi / 4 * D_i**2 * L_TAPA * 0.75   # 25 % aligerada
            m_tob, Lc, Ld = masa_tobera(D_i, 26.7e-3, d_e)
            print(f"\n {m['nombre']} t={t*1e3:.2f} mm: D_i={D_i*1e3:.2f}  liner={e_liner*1e3:.2f} mm  "
                  f"P_fluencia={P_fl/1e6:.1f} MPa (FS {P_fl/P_MEOP:.1f})  P_rotura={P_rot/1e6:.1f} MPa (FS {P_rot/P_MEOP:.1f})")
            print(f"   pernos: F_tapa={F/1e3:.2f} kN  corte={cc/1e3:.2f}  apoyo={ca/1e3:.2f}  desgarro={cd/1e3:.2f} kN "
                  f"-> n={n} M5 por tapa, paso {paso_perno*1e3:.1f} mm")
            print(f"   tapa plana Al: t_min={t_tapa*1e3:.1f} mm  masa≈{m_tapa:.3f} kg  tobera≈{m_tob:.3f} kg (Lc {Lc*1e3:.0f}, Ld {Ld*1e3:.0f} mm)")
            for g, Lg in L_GRANO.items():
                L_t = Lg + 2 * L_TAPA + L_EXTRA
                m_tubo = m["rho"] * math.pi / 4 * (OD**2 - D_i**2) * L_t
                m_liner = RHO_LINER * math.pi * (D_GRANO + 2 * DELTA + e_liner) * e_liner * Lg
                m_pernos = 2 * n * 0.004
                m_otros = 0.05 + m_pernos
                m_estr = m_tubo + m_liner + m_tapa + m_tob + m_otros
                zeta = MP / (MP + m_estr)
                marg = M0 - MP - m_estr - M_RESTO
                print(f"   {g:7s}: L_tubo={L_t*1e3:.0f} mm  tubo={m_tubo:.2f}  liner={m_liner:.2f}  tapa={m_tapa:.2f}  "
                      f"tobera={m_tob:.2f}  otros={m_otros:.2f}  -> estructura={m_estr:.2f} kg  zeta={zeta:.3f}  margen={marg:+.2f} kg")
