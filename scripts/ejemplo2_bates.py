"""Ejemplo 2: grano BATES + carcasa de aluminio 6061-T6 (pasos 6 y 8 a 12).

La geometría del grano es la misma del ejemplo 1: las ecuaciones de los
pasos 8 a 11 no contienen el material. Este script reutiliza las funciones de
scripts/ejemplo1_bates.py y agrega lo propio del aluminio: el presupuesto de
masa con otra fracción de propelente y el efecto de un liner más grueso.

Todas las cuentas son fórmulas cerradas; no hay simulación.

Uso:  python3 scripts/ejemplo2_bates.py
"""
import math
from comun import r_knsb, M0, M_RESTO
from ejemplo1_bates import MP, VP, TB, geometria, k_para_N, DELTA

ZETA = 0.55          # fracción de propelente supuesta, aluminio 6061-T6
N = 5                # número de segmentos (igual al ejemplo 1)
PARED = 3.0e-3       # pared del tubo supuesta hasta la etapa de carcasa [m]

if __name__ == "__main__":
    print(f"Misión común: m_p={MP:.3f} kg  V_p={VP*1e6:.0f} cm3  t_b={TB:.3f} s")

    # Paso 6
    m_motor = MP / ZETA
    print(f"\nPaso 6: m_motor={m_motor:.2f}  estructura={m_motor-MP:.2f}  disponible resto={M0-m_motor:.2f}  "
          f"necesario={M_RESTO:.2f}  margen={M0-m_motor-M_RESTO:+.2f} kg  total={MP+(m_motor-MP)+M_RESTO:.2f} kg")
    for z in (0.45, 0.50, 0.55, 0.60):
        mm = MP / z
        print(f"   zeta={z:.2f}: motor {mm:.2f} kg  estructura {mm-MP:.2f} kg  margen {M0 - mm - M_RESTO:+.2f} kg")
    print(f"   zeta_min={MP/(M0-M_RESTO):.3f}  estructura max={M0-M_RESTO-MP:.2f} kg")

    # Pasos 8 a 11: misma geometría que el ejemplo 1
    w = r_knsb(2.5) * TB
    k = k_para_N(N, w)
    D, d0, L0, V = geometria(k, w)
    print(f"\nPasos 8-11 (igual al ejemplo 1): w={w*1e3:.2f} mm  k={k:.3f}  D={D*1e3:.2f}  d0={d0*1e3:.2f}  L0={L0*1e3:.2f} mm")

    # Paso 12: liner más grueso para proteger el aluminio
    print("\nPaso 12: efecto del espesor de liner")
    for e in (1.0e-3, 1.5e-3, 2.0e-3):
        D_int = D + 2 * e + 2 * DELTA
        print(f"   liner {e*1e3:.1f} mm: D_int={D_int*1e3:.1f} mm  exterior con pared de 3 mm ≈ {(D_int+2*PARED)*1e3:.1f} mm")
