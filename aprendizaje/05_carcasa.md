# Aprendizaje · Carcasa

<!--
Este archivo agrega a la página de Carcasa el glosario (al pasar el mouse),
las preguntas de repaso y las calculadoras "Prueba tú". Cualquiera del equipo
puede editarlo por pull request: el formato está explicado en
scripts/aprendizaje.py. Reglas para las preguntas:
- Nada de preguntas que se respondan copiando un número del texto.
- Cada opción incorrecta es un error que alguien podría cometer de verdad,
  y su explicación dice por qué es un error.
- Cada pregunta usa solo lo que se calculó hasta ese paso.
-->

## Glosario
- **límite elástico**: El esfuerzo a partir del cual el material queda deformado para siempre. Por debajo de él, la pieza vuelve a su forma al quitar la carga. Símbolo σy.
- **resistencia última**: El esfuerzo máximo que soporta el material antes de romperse. Siempre es mayor que el límite elástico. Símbolo σu.
- **factor de seguridad**: Cuántas veces cabe la carga de operación en la carga que daña la pieza. FS = 2 significa que la carcasa aguanta el doble de la presión esperada antes de deformarse.
- **prueba hidrostática**: Llenar la carcasa de agua y subirle la presión por encima de la de operación, antes de cualquier encendido, para comprobar que no fuga ni se deforma.
- **esfuerzo circunferencial**: El esfuerzo que tiende a abrir el tubo a lo largo, como cuando una salchicha se revienta por el costado. Es el doble del axial.
- **esfuerzo axial**: El esfuerzo a lo largo del tubo, el que tiende a arrancar las tapas. Es la mitad del circunferencial.
- **pared delgada**: Un tubo cuya pared es mucho menor que su diámetro (t/D menor que 0.05). Permite suponer que el esfuerzo es igual en todo el espesor.
- **liner**: Tubo de cartón fenólico entre el grano y la carcasa. Aísla la pared del calor de la combustión.
- **difusividad térmica**: Qué tan rápido avanza el calor dentro de un material. Un valor bajo, como el del cartón fenólico, significa que el calor tarda en atravesarlo.
- **aplastamiento**: Falla en la que el perno empuja el borde del agujero y lo ovala. Manda cuando la pared es delgada.
- **desgarro**: Falla en la que la pared se rasga desde el agujero hasta el extremo del tubo. Depende de la distancia al borde.
- **área resistente**: La sección útil de un perno roscado, menor que la del círculo de su diámetro nominal porque la rosca quita material. Para M5 es 14.2 mm².
- **fracción de propelente**: La parte de la masa del motor que es propelente: ζ = masa de propelente / (propelente + estructura). Cuanto mayor, más eficiente el motor.
- **fluencia**: Deformación permanente que empieza cuando el esfuerzo llega al límite elástico.
- **O-rings**: Anillos de goma en ranuras de la tapa y la tobera que sellan los gases para que no escapen entre la tapa y el tubo.

## Datos de entrada

### Pregunta: El aluminio 6061-T6 tiene 276 MPa de límite elástico en catálogo. ¿Por qué la pared se diseña con 214 MPa?
- [ ] Porque se le aplica un factor de seguridad extra al aluminio :: No. El factor de seguridad va aparte (paso 17). El 214 MPa es una propiedad del material, no un margen.
- [x] Porque a ~150 °C el 6061-T6 pierde resistencia, y la pared puede calentarse durante el vuelo :: Correcto. El diseño debe valer en el peor estado del material. Por eso en el paso 18 hay una comprobación térmica.
- [ ] Porque el tubo comercial es de menor calidad que el de catálogo :: No es la razón del cálculo. La calidad real se verifica con el certificado del material (SD.1), no bajando el valor a ojo.

## Paso 17

### Pregunta: Una grieta en el grano sube la presión a 8 MPa en una carcasa diseñada con MEOP 3.0 MPa y FS = 2. ¿Qué le pasa?
- [ ] Nada: el factor de seguridad la protege :: No. FS = 2 cubre hasta 6 MPa en el límite elástico. A 8 MPa ya lo pasó. Además, el FS no está pensado para grietas (S17.1).
- [x] La pared pasa el límite elástico y queda deformada para siempre, aunque no necesariamente reviente :: Correcto. A 6 MPa empieza la fluencia; la rotura depende de la resistencia última, que es mayor. Pero la carcasa ya no es segura ni reutilizable.
- [ ] Revienta justo al llegar a 6 MPa :: No. A 6 MPa llega al límite elástico, que es deformación permanente, no rotura. Confundir fluencia con rotura es un error común.

### Pregunta: ¿Por qué la prueba hidrostática se hace con agua y no con aire comprimido?
- [ ] Porque el agua reproduce mejor los gases de la combustión :: No. La prueba no reproduce la temperatura ni los gases; solo la presión.
- [x] Porque el agua casi no se comprime: guarda muy poca energía, y si la carcasa falla la presión cae al instante sin explosión :: Correcto. El aire a la misma presión guarda muchísima más energía, y una falla lanza fragmentos. Es una decisión de seguridad.
- [ ] Porque con aire la presión no llega a 4.5 MPa :: No. Con un compresor se puede llegar; el problema es la energía almacenada, no la presión.

### Prueba tú: la presión de diseño
Mueve la MEOP y el factor de seguridad. Busca el FS más bajo con el que la prueba hidrostática todavía no deforma la carcasa.
- entrada `P` $P_{MEOP}$ [MPa] = 3.0 (1 a 6, paso 0.1)
- entrada `FS` $FS$ [—] = 2.0 (1 a 3, paso 0.1)
- resultado `Pdis` Presión de fluencia $P_{dis}$ [MPa] = FS*P
- resultado `Ph` Prueba hidrostática $P_{hidro}$ [MPa] = 1.5*P
- criterio `P >= 2.94` La MEOP cubre el caso desfavorable del modelo de cámara (2.94 MPa)
- criterio `Ph < Pdis` La prueba hidrostática queda por debajo de la fluencia

## Paso 18

### Pregunta: Un tubo cerrado con presión por dentro, ¿por dónde tiende a abrirse primero?
- [ ] Alrededor, separándose en dos mitades (se arranca una tapa) :: No. Ese es el esfuerzo axial, y es la mitad del circunferencial.
- [x] A lo largo, con una grieta paralela al eje del tubo :: Correcto. El esfuerzo circunferencial es PD/2t, el doble del axial. Por eso es el que dimensiona la pared.
- [ ] Por igual en todas las direcciones :: No. En un cilindro los dos esfuerzos son distintos; solo en una esfera son iguales.

### Pregunta: A la misma presión y con el mismo material, el diámetro interior se duplica. ¿Qué espesor mínimo hace falta?
- [ ] El mismo: la presión no cambió :: No. La fuerza que abre el tubo por unidad de largo es P·D, y crece con el diámetro.
- [x] El doble :: Correcto. t_min = FS·P·D/(2σy) es proporcional a D. Por eso los motores grandes tienen paredes más gruesas.
- [ ] Cuatro veces, porque el área crece con el diámetro al cuadrado :: No. El área sí crece con D², pero aquí lo que importa es la fuerza por unidad de largo, P·D, resistida por las dos paredes de espesor t.

### Pregunta: Si la combustión durara 4 veces más (5.6 s en vez de 1.4 s), ¿hasta dónde llegaría el calor dentro del liner?
- [ ] Cuatro veces más hondo, 1.6 mm: atravesaría el liner :: No. La penetración crece con la raíz del tiempo, δ ≈ √(αt), no con el tiempo.
- [x] El doble, unos 0.8 mm: casi todo el liner de 1 mm :: Correcto. √4 = 2. El margen térmico del aluminio se reduce mucho con quemados largos.
- [ ] Igual, 0.41 mm: depende solo del material :: No. δ depende del material (α) y también del tiempo.

### Prueba tú: la pared del tubo
Empieza con el acero 304 de 1.24 mm. Luego pon el aluminio caliente (σy = 214 MPa, D_i = 69.84 mm) y busca el espesor más delgado que todavía cumple.
- entrada `P` Presión $P_{MEOP}$ [MPa] = 3.0 (1 a 6, paso 0.1)
- entrada `Di` Diámetro interior $D_i$ [mm] = 73.72 (60 a 80, paso 0.01)
- entrada `t` Espesor de pared $t$ [mm] = 1.24 (0.5 a 5, paso 0.01)
- entrada `sy` Límite elástico $\sigma_y$ [MPa] = 205 (100 a 350, paso 1)
- resultado `sh` Esfuerzo $\sigma_h$ [MPa] = P*Di/(2*t)
- resultado `FSr` Factor de seguridad [—] = sy/sh
- resultado `tmin` Espesor mínimo con FS 2 [mm] = 2*P*Di/(2*sy)
- criterio `FSr >= 2` El factor de seguridad es al menos 2
- criterio `t/Di < 0.05` Vale la fórmula de pared delgada (t/D_i < 0.05)

## Paso 19

### Pregunta: En el tubo de acero de 1.24 mm hacen falta 15 pernos por tapa. ¿Qué cambio reduce más ese número?
- [ ] Pernos de acero más resistente (A4-80 en vez de A2-70) :: No. En el acero el corte del perno no manda: la pared falla antes por aplastamiento, y eso no depende del material del perno.
- [x] Más espesor de pared en la zona de los pernos (un anillo de refuerzo) o un perno de mayor diámetro :: Correcto. La capacidad al aplastamiento es 1.4·σy·d·t: crece con el espesor t y con el diámetro d del perno.
- [ ] Acercar los agujeros al borde del tubo para que quepan más :: No. Con menos distancia al borde baja la capacidad al desgarro (e − d/2), y la separación entre pernos no cambia.

### Pregunta: Si el motor fuera el doble de largo con el mismo diámetro y la misma presión, ¿qué fuerza soportaría cada tapa?
- [ ] El doble, porque hay el doble de gas empujando :: No. La presión actúa sobre el área de la tapa; el volumen de gas no cambia esa fuerza.
- [x] La misma: F = P·π·D_i²/4 solo depende de la presión y del diámetro :: Correcto. Por eso el número de pernos no cambia con el largo del motor.
- [ ] La mitad, porque la presión se reparte en más pared :: No. La pared lateral no sostiene la tapa; la sostienen los pernos.

### Prueba tú: los pernos de la tapa
Empieza con el acero. Cambia a aluminio 3.18 mm (D_i 69.84, σy 276, σu 310) y mira qué modo de falla pasa a mandar.
- entrada `P` Presión $P_{MEOP}$ [MPa] = 3.0 (1 a 6, paso 0.1)
- entrada `Di` Diámetro interior $D_i$ [mm] = 73.72 (60 a 80, paso 0.01)
- entrada `t` Espesor de pared $t$ [mm] = 1.24 (0.5 a 5, paso 0.01)
- entrada `sy` Límite elástico $\sigma_y$ [MPa] = 205 (100 a 350, paso 1)
- entrada `su` Resistencia última $\sigma_u$ [MPa] = 515 (200 a 700, paso 1)
- resultado `F` Fuerza en la tapa [kN] = P*PI/4*Di*Di/1000
- resultado `Cc` Corte de un perno M5 [kN] = 0.6*700*14.2/1000
- resultado `Ca` Aplastamiento de la pared [kN] = 1.4*sy*5*t/1000
- resultado `Cd` Desgarro hacia el borde [kN] = 2*(10-2.5)*t*0.6*su/1000
- resultado `n` Pernos por tapa con FS 2 [—] = ceil(2*F/min(Cc, Ca, Cd))
- resultado `s` Separación entre pernos [mm] = PI*Di/n
- criterio `s >= 15` Caben: la separación es al menos 3 diámetros (15 mm)

## Paso 20

### Pregunta: El cálculo pide una tapa de 5.7 mm. ¿Por qué la tapa real tiene 25 mm?
- [ ] Para subir el factor de seguridad a un valor más cómodo :: No. El factor de seguridad ya está en el cálculo de los 5.7 mm.
- [x] Porque tiene que alojar las ranuras de los O-rings y los agujeros roscados de los pernos :: Correcto. Aquí el espesor lo decide la función de la pieza, no la presión. Pasa seguido en diseño mecánico.
- [ ] Porque 5.7 mm no existe como medida comercial de placa :: No. La tapa se mecaniza de una barra, y se puede dejar cualquier espesor.

### Pregunta: La tapa se calculó como placa apoyada en el borde. En realidad está sujeta por los pernos y el tubo. ¿El cálculo queda del lado seguro?
- [x] Sí: una placa empotrada tiene un esfuerzo máximo menor que una apoyada, así que suponer apoyada pide más espesor :: Correcto. Empotrada el máximo es ≈ 0.75·P·a²/t²; apoyada es ≈ 1.25·P·a²/t². Cuando no se sabe bien cómo está sujeta, se elige la suposición que da más espesor.
- [ ] No: la placa apoyada es el caso más favorable :: No. Apoyada en el borde, la placa puede girar y se flexiona más en el centro; es el caso más desfavorable de los dos.
- [ ] Da igual: el tipo de apoyo no cambia el esfuerzo :: No. El apoyo cambia el esfuerzo máximo casi al doble entre un caso y otro.

### Prueba tú: el espesor de la tapa
Mira cómo crece el espesor mínimo con el diámetro y con la presión.
- entrada `P` Presión $P_{MEOP}$ [MPa] = 3.0 (1 a 6, paso 0.1)
- entrada `Di` Diámetro interior $D_i$ [mm] = 69.84 (40 a 120, paso 0.01)
- entrada `sy` Límite elástico $\sigma_y$ [MPa] = 276 (100 a 350, paso 1)
- resultado `tmin` Espesor mínimo con FS 2 [mm] = sqrt(3*3.33*P*(Di/2)*(Di/2)/(8*sy/2))
- criterio `tmin <= 25` Cabe en la tapa de 25 mm

## Paso 21

### Pregunta: El tubo de acero de 1.24 mm no se consigue y toca usar el de 1.65 mm. ¿Qué diseño sigue cerrando el presupuesto de masa?
- [ ] Los dos: 0.41 mm más de pared no cambia nada :: No. En el tubo de 637 mm, esa pared extra suma cerca de 0.5 kg de tubo, y el BATES solo tenía 0.10 kg de margen.
- [x] Solo el Finocyl, por 50 g (+0.05 kg); el BATES queda en −0.31 kg :: Correcto. El Finocyl tiene 97 mm menos de propelente y de tubo. Aun así, 50 g es un margen que cualquier estimación puede comerse.
- [ ] Ninguno :: No. Revisa la tabla de la fila 4: el Finocyl con 1.65 mm queda en +0.05 kg.

### Pregunta: El ejemplo 2 supuso ζ = 0.55 para el aluminio, pero salió 0.43. ¿Qué explica la diferencia?
- [ ] El aluminio es más denso que el acero :: No. Es al revés: 2700 frente a 8000 kg/m³.
- [x] La tobera y la tapa pesan casi lo mismo con cualquier tubo, y en un motor liviano esas piezas fijas pesan mucho en proporción :: Correcto. Solo el tubo se aligera con el aluminio; la tobera de acero (~0.6 kg) no cambia.
- [ ] Hay menos propelente en el ejemplo 2 :: No. Los tres ejemplos llevan los mismos 1.792 kg de propelente.

### Prueba tú: el presupuesto de masa
Empieza con el ejemplo 1 (3.16 kg de estructura). ¿Cuántos gramos más puede pesar la tobera antes de que deje de cerrar?
- entrada `mp` Propelente $m_p$ [kg] = 1.792 (1 a 3, paso 0.001)
- entrada `me` Estructura del motor $m_{estr}$ [kg] = 3.16 (1 a 5, paso 0.01)
- entrada `mr` Resto del cohete $m_{resto}$ [kg] = 4.95 (3 a 7, paso 0.01)
- resultado `z` Fracción de propelente $\zeta$ [—] = mp/(mp+me)
- resultado `mg` Margen [kg] = 10-mp-me-mr
- criterio `mg >= 0` Cierra el presupuesto de 10 kg
