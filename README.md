# Atlas X — Propulsión

Diseño de un motor cohete de propelente sólido para el cohete Atlas X.

## 🌐 Página web

- **Portada:** https://atlasx-rocketry.github.io/motor-solido/
- **Misión común (con animación interactiva):** https://atlasx-rocketry.github.io/motor-solido/ejemplos/mision_comun.html
- **Ejemplo 1 (BATES + acero 304):** https://atlasx-rocketry.github.io/motor-solido/ejemplos/ejemplo_1.html
- **Ejemplo 2 (BATES + aluminio 6061-T6):** https://atlasx-rocketry.github.io/motor-solido/ejemplos/ejemplo_2.html
- **Ejemplo 3 (Finocyl + acero 304):** https://atlasx-rocketry.github.io/motor-solido/ejemplos/ejemplo_3.html
- **Modelo de cámara (pasos 13 a 16):** https://atlasx-rocketry.github.io/motor-solido/ejemplos/modelo_camara.html
- **Carcasa (pasos 17 a 21):** https://atlasx-rocketry.github.io/motor-solido/ejemplos/carcasa.html
- **Tobera (pasos 22 a 25):** https://atlasx-rocketry.github.io/motor-solido/ejemplos/tobera.html

Publicada con GitHub Pages desde la rama `main`.

## Contenido

### Ecuaciones (solo símbolos)

| Archivo | Qué contiene |
|---|---|
| [`docs/01_mision_a_geometria.md`](docs/01_mision_a_geometria.md) | Cadena de ecuaciones: de la misión a las longitudes del grano BATES (pasos 1–12) |
| [`docs/02_numero_de_granos.md`](docs/02_numero_de_granos.md) | Cómo se define el número de segmentos N: mínimo por volumen, máximo por flujo másico, espacio |
| [`docs/03_geometria_finocyl.md`](docs/03_geometria_finocyl.md) | Ecuaciones del grano Finocyl (reemplazan a los pasos 8–11) |

### Ejemplos aplicados (hasta el paso 12)

Misión: 10 kg como máximo al despegue (con motor y carga útil), 1000 m de apogeo AGL, fuselaje de **100 mm (10 cm)**, propelente KNSB.

| Archivo | Qué contiene |
|---|---|
| [`ejemplos/00_mision_comun.md`](ejemplos/00_mision_comun.md) | Pasos 1–7, iguales para los tres ejemplos (versión página: `ejemplos/mision_comun.html`) |
| [`ejemplos/ejemplo_1_bates_acero304.md`](ejemplos/ejemplo_1_bates_acero304.md) | BATES + acero AISI 304 |
| [`ejemplos/ejemplo_2_bates_al6061.md`](ejemplos/ejemplo_2_bates_al6061.md) | BATES + aluminio 6061-T6 |
| [`ejemplos/ejemplo_3_finocyl_acero304.md`](ejemplos/ejemplo_3_finocyl_acero304.md) | Finocyl + acero AISI 304 |

### Scripts (Python 3 + numpy)

```bash
python3 scripts/comun.py                    # misión común
python3 scripts/verificar_documento.py      # comprueba las cuentas de los pasos 1 a 3 y propelente
python3 scripts/paso4_simulacion.py         # valores simulados del paso 4 (13 casos)
python3 scripts/ejemplo1_bates.py           # ejemplo 1 (versión nueva)
python3 scripts/ejemplo2_bates.py           # ejemplo 2
python3 scripts/ejemplo3_finocyl.py         # ejemplo 3 (~60 s, búsqueda de geometría)
python3 scripts/camara.py                   # modelo de cámara (pasos 13 a 16)
python3 scripts/carcasa.py                  # carcasa (pasos 17 a 21)
python3 scripts/tobera.py                   # tobera (pasos 22 a 25)
```

Para regenerar **todo el sitio** de una vez (requiere `pip install markdown`):

```bash
python3 scripts/construir_sitio.py
```

No hace falta hacerlo a mano: al entrar un cambio a `main`, la automatización de GitHub (`.github/workflows/sitio.yml`) lo ejecuta. Para regenerar una sola página:

```bash
python3 scripts/md_a_html.py ejemplos/00_mision_comun.md ejemplos/mision_comun.html ejemplos/mision_comun_animacion.html
python3 scripts/md_a_html.py ejemplos/ejemplo_1_bates_acero304.md ejemplos/ejemplo_1.html ejemplos/ejemplo_1_animacion.html
python3 scripts/md_a_html.py ejemplos/ejemplo_2_bates_al6061.md ejemplos/ejemplo_2.html ejemplos/ejemplo_1_animacion.html
python3 scripts/md_a_html.py ejemplos/ejemplo_3_finocyl_acero304.md ejemplos/ejemplo_3.html
python3 scripts/md_a_html.py ejemplos/04_modelo_camara.md ejemplos/modelo_camara.html
python3 scripts/md_a_html.py ejemplos/05_carcasa.md ejemplos/carcasa.html
python3 scripts/md_a_html.py ejemplos/06_tobera.md ejemplos/tobera.html
```

## Aportar

El equipo aporta con **ejercicios**: cada estudiante rehace la cadena de diseño desde el paso 1 en Google Colab, diseña una variante del motor y la entrega por pull request. La comprobación automática (`ejercicios/comprobar.py`) ejecuta los cuadernos y compara los resultados con la guía. Todo está explicado en [CONTRIBUTING.md](CONTRIBUTING.md) y en la [página de ejercicios](https://atlasx-rocketry.github.io/motor-solido/ejemplos/ejercicios.html).

## Resumen de resultados

Configuración de **100 mm**. Misión común (pasos 1 a 7): impulso requerido 1523 N·s (1554 N·s con lanzamiento a 80°), impulso de diseño **1828 N·s** (clase K), empuje de 1600 N (salida del riel a 30 m/s), **1.792 kg** de propelente, **1025 cm³**, tiempo de combustión de diseño 1.14 s.

El resto del cohete tiene asignados **4.95 kg**, con la carga útil mínima de LASC (0.8 kg) incluida. Para que el cohete no supere 10 kg, el motor debe lograr **ζ ≥ 0.355** (estructura del motor ≤ 3.26 kg).

**Ejemplo 1 (BATES + acero 304), actualizado a 100 mm:** 5 segmentos de D = 67.4 mm, d₀ = 49.6 mm y L₀ = 125.8 mm (alma de 8.86 mm). Tubo de 69.9 mm de diámetro interior y 637 mm de granos. Con ζ = 0.40 el presupuesto **cierra con +0.57 kg**.

**Ejemplo 2 (BATES + aluminio 6061-T6), actualizado a 100 mm:** el mismo grano del ejemplo 1. Con ζ = 0.55 el presupuesto **cierra con +1.79 kg** (cohete de 8.21 kg). El aluminio exige que la pared no supere ~150 °C: el liner debe revisarse con un análisis térmico.

**Ejemplo 3 (Finocyl + acero 304), actualizado a 100 mm:** 12 aletas de 4 × 3 mm sobre un núcleo de 44 mm, un solo grano de **540 mm** (15 % más corto que el BATES) y carga volumétrica de 53 %. Variación de área de 2.7 % y flujo másico de 944 kg/m²s. Margen de masa +0.57 kg con ζ = 0.40, algo mayor por el tubo más corto.

> ⚠️ ζ es un supuesto. Se verifica en la etapa siguiente (modelo de cámara →
> P_max → espesor de pared con SF 1.5–2 → masa real de la carcasa).

**Modelo de cámara (pasos 13 a 16):** garganta de **26.7 mm** (BATES) y 26.5 mm (Finocyl), $K_n$ ≈ 206. Presión máxima simulada de **2.50 MPa** y 2.55 MPa, dentro de la meseta del KNSB; con regresión +10 % y $c^*$ +5 % llega a ~2.9 MPa. Impulso de 1828 N·s y salida del riel a 31 m/s con la curva de empuje real. $c^*$, $\gamma$ y $T_c$ son provisionales.

**Carcasa (pasos 17 a 21):** presión de diseño 3.0 MPa con FS = 2; la presión pide solo ~1 mm de pared. Tubos de 76.2 mm: acero 304 de 1.24 mm (15 pernos M5 por tapa) y aluminio 6061-T6 de 3.18 mm (6 pernos). ζ real: **0.36** (ej. 1), **0.43** (ej. 2) y **0.39** (ej. 3); márgenes de +0.10, +0.82 y +0.40 kg. La ζ supuesta para aluminio (0.55) era optimista. Tobera estimada, pendiente de diseño.

**Tobera (pasos 22 a 25):** cónica, ε = 4.0, salida de 53.4 mm, convergente 45° y divergente 15°, ~77 mm de largo. C_F ideal con divergencia 1.440: el I_sp de 104 s equivale a 79 % de eficiencia (conservador). Acero ~0.64 kg o grafito + aluminio ~0.28 kg. Con grafito, ζ = 0.39 / 0.46 / 0.42 y márgenes +0.50 / +1.19 / +0.80 kg (ejemplos 1 / 2 / 3).

## Estado

- [x] Ecuaciones: misión → geometría (BATES y Finocyl)
- [x] Misión común recalculada para 100 mm (pasos 1 a 7)
- [x] Ejemplo 1 recalculado para 100 mm
- [x] Ejemplo 2 recalculado para 100 mm
- [x] Ejemplo 3 recalculado para 100 mm
- [x] Modelo de cámara: P(t), Kn, garganta (pasos 13 a 16)
- [x] Carcasa: espesor de pared, tapas, ζ real (pasos 17 a 21)
- [x] Tobera (pasos 22 a 25)
- [x] Modelo 3D: script de Fusion 360 y archivos STEP (`fusion/`)
- [x] Video de medidas (`video/medidas_motor.mp4`, 76 s) y su animación interactiva (`video/medidas_motor.html`)
- [x] Ejercicios para el equipo: plantillas de Colab, comprobación automática y guía [Cómo aportar](CONTRIBUTING.md)
- [ ] Prueba hidrostática y prueba estática

## Seguridad

Un motor de alta potencia requiere, antes de cualquier vuelo: pruebas estáticas en
banco con distancia de seguridad, prueba hidrostática de la carcasa y los permisos
que exija la normativa local.
