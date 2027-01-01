# Modelo 3D del motor (Fusion 360)

Dos caminos para tener el motor en Fusion 360. Los dos usan las mismas medidas de la guía.

## 1. Script de Fusion 360 (paramétrico, recomendado)

Carpeta `motor_atlas/`. Construye el motor con historial de operaciones (bocetos, extrusiones, revoluciones y patrones), así que se puede editar en Fusion.

1. Descargar el repositorio (o solo la carpeta `fusion/motor_atlas`).
2. En Fusion 360: **Utilidades → Complementos → Scripts y complementos** (atajo: Shift + S).
3. Pestaña **Scripts** → botón **+** → elegir la carpeta `motor_atlas`.
4. Seleccionar `motor_atlas` → **Ejecutar**.
5. Elegir el ejemplo (**1**, **2** o **3**) y la tobera (**A**: acero; **B**: aluminio + grafito).

Se crea un diseño nuevo con cinco componentes: tubo, liner, granos, tapa delantera y tobera. Al terminar, un mensaje muestra las medidas, el volumen de propelente del modelo (debe dar ~1024.7 cm³) y las masas estimadas para comparar con **Inspeccionar → Propiedades**.

El script asigna materiales de la biblioteca de Fusion si los encuentra (acero 304, aluminio 6061, acero). El KNSB y el cartón fenólico no están en la biblioteca: los granos y el liner quedan sin material.

## 2. Archivos STEP (respaldo)

Carpeta `step/`. Se abren directamente en Fusion (**Archivo → Abrir → Abrir desde mi equipo**), pero sin historial.

| Archivo | Motor |
|---|---|
| `motor_ejemplo1_toberaA.step` | BATES + acero 304, tobera de acero |
| `motor_ejemplo1_toberaB.step` | BATES + acero 304, tobera de aluminio + grafito |
| `motor_ejemplo2_toberaB.step` | BATES + aluminio 6061-T6, tobera de aluminio + grafito |
| `motor_ejemplo3_toberaB.step` | Finocyl + acero 304, tobera de aluminio + grafito |

Se generan con `python3 fusion/generar_step.py` (requiere `pip install cadquery`), que usa la geometría del script de Fusion.

## Qué incluye el modelo

| Pieza | Detalle | Origen |
|---|---|---|
| Tubo | 76.2 mm × 1.24 mm (acero) o × 3.18 mm (aluminio); agujeros de 5 mm a 10 mm de cada extremo | Carcasa, pasos 18 y 19 |
| Liner | 2.94 mm (acero) o 1.0 mm (aluminio) | Carcasa, paso 18 |
| Granos | BATES: 5 × (67.35 / 49.62 / 125.84 mm), separados 2 mm. Finocyl: 12 aletas de 4 × 3 mm sobre núcleo de 44 mm, 540 mm | Ejemplos 1 a 3 |
| Tapa delantera | Aluminio, 25 mm, aligerada, ranura de O-ring y agujeros para rosca M5 | Carcasa, pasos 19 y 20 |
| Tobera | Cónica, garganta 26.7 mm (26.5 mm en el Finocyl), salida 53.4 mm, 45° / 15° | Tobera, pasos 22 a 25 |

## Qué no incluye (por definir en el diseño de detalle)

- Medidas normalizadas de las ranuras de O-ring (la ranura del modelo es de 2.4 mm de ancho y 1.8 mm de profundidad, de referencia).
- Roscas de los agujeros (el modelo tiene el agujero de broca de 4.2 mm para M5).
- Inhibidor de los extremos del Finocyl, encendedor y soporte del motor en el fuselaje.
- Redondeo de la garganta (S24.3 de la tobera).
