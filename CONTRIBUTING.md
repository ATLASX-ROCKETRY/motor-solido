# Cómo aportar al motor de Atlas X

Esta guía es para el equipo de propulsión. No hace falta saber de GitHub ni instalar nada: todo se hace en el navegador, con **GitHub** y **Google Colab**.

Cada aporte queda **a tu nombre** en el historial del repositorio. Así se ve quién diseñó cada parte del motor.

---

## 1. Antes de empezar (una sola vez)

1. **Crea tu cuenta** en [github.com](https://github.com/signup). Usa tu nombre real o uno que el equipo reconozca.
2. **Envíale tu usuario a la líder técnica** para que te agregue al repositorio. Te llegará una invitación por correo: acéptala.
3. **Configura tu nombre en los commits:** en GitHub, *Settings → Emails*, revisa que tu correo esté verificado. Los commits hechos desde la web y desde Colab usan ese nombre y ese correo.
4. **Conecta Colab con GitHub:** la primera vez que uses *Archivo → Guardar una copia en GitHub*, Colab te pide autorización. Acepta y, si aparece la organización **ATLASX-ROCKETRY**, pide acceso. Si no aparece, avísale a la líder técnica: la organización tiene que aprobar a Colab una vez.

---

## 2. Las palabras que vas a ver

| Palabra | Qué es |
|---|---|
| **Repositorio** | La carpeta del proyecto en GitHub, con todo su historial |
| **Commit** | Un cambio guardado, con tu nombre, la fecha y un mensaje que explica qué hiciste |
| **Rama** | Una copia del proyecto donde trabajas sin tocar la versión oficial (`main`) |
| **Pull request (PR)** | La solicitud para que tu rama entre a `main`. Ahí se revisa y se conversa |
| **Revisión** | La líder técnica lee tu PR, comenta y lo aprueba o te pide cambios |
| **Comprobación automática** | Un programa que ejecuta tu cuaderno y compara tus resultados con la guía |

---

## 3. Tu primer aporte: presentarte (10 minutos)

Sirve para aprender el ciclo completo sin riesgo.

1. En el repositorio entra a `ejercicios/entregas/` y pulsa **Add file → Create new file**.
2. Escribe como nombre `tu-usuario/variante.txt` (la `/` crea tu carpeta).
3. Adentro escribe la variante que vas a diseñar: `E1`, `E2` o `E3` (ver la [página de ejercicios](https://atlasx-rocketry.github.io/motor-solido/ejemplos/ejercicios.html)).
4. Pulsa **Commit changes**, elige **Create a new branch**, nómbrala `ejercicios/tu-usuario` y confirma.
5. GitHub te ofrece abrir un **pull request**: hazlo. Título: *Me uno a los ejercicios: variante E2*.
6. Espera la revisión. Cuando lo aprueben, tu carpeta ya está en el proyecto.

---

## 4. Entregar un paso de los ejercicios

Cada paso tiene una **plantilla de Colab** en la [página de ejercicios](https://atlasx-rocketry.github.io/motor-solido/ejemplos/ejercicios.html).

1. **Abre la plantilla** con el botón *Abrir en Colab* del paso.
2. **Trabaja en Drive:** *Archivo → Guardar una copia en Drive*, en la carpeta del equipo. Esa copia es tu borrador.
3. **Escribe el cálculo:**
   - cada ecuación va explicada en una celda de texto antes del código;
   - los datos de la misión se leen de `M`, nunca se escriben a mano;
   - al final, el cuaderno imprime sus resultados con `resultado("clave", valor, "unidad")`.
4. **Prueba de cero:** *Entorno de ejecución → Reiniciar y ejecutar todo*. Si falla aquí, también falla en la comprobación.
5. **Entrega:** *Archivo → Guardar una copia en GitHub*:
   - repositorio: `ATLASX-ROCKETRY/motor-solido`;
   - rama: `ejercicios/tu-usuario`;
   - ruta: `ejercicios/entregas/tu-usuario/paso_N.ipynb`;
   - mensaje: qué hiciste, por ejemplo *Paso 4: simulación del vuelo con arrastre*.
6. **Documenta** el paso en `ejercicios/entregas/tu-usuario/documento.md` (en GitHub: abre el archivo y pulsa el lápiz). Usa el formato de hoja dividida del [ejemplo resuelto](ejercicios/entregas/_ejemplo/documento.md).
7. **Abre el pull request** desde tu rama. Título: *Ejercicio E2 · paso 4*.
8. **Mira la comprobación:** en el PR, pestaña *Checks → Comprobar ejercicios → Summary*, aparece tu tabla de resultados.
9. **Conversa la revisión:** responde los comentarios, corrige en Colab y vuelve a guardar en la misma rama. El PR se actualiza solo.

> **Un paso por pull request.** Es más fácil de revisar y aprendes más con cada revisión.

---

## 5. Reglas del documento

Son las mismas de toda la guía. La revisión las pide siempre:

1. **Hoja dividida:** a la izquierda la **resolución**; a la derecha las **suposiciones y su análisis**.
2. **Solo lo que ya se calculó:** cada paso usa resultados de pasos anteriores, nunca de los siguientes. La única excepción es la línea *Con este resultado →*.
3. **Cada variable y cada término explicados**, con su unidad.
4. **Sensibilidad con razones:** si pruebas varios valores, di por qué elegiste esos.
5. **Lo simulado se marca:** un resultado que sale de una simulación dice *(simulado)* y nombra el cuaderno.
6. **Nada inventado:** todo número viene de una fuente, de un cálculo o de una suposición declarada.
7. **Escribe para una compañera que no estuvo:** claro, ordenado y sin saltos.

---

## 6. Otros aportes

| Quieres… | Abre un issue con la plantilla |
|---|---|
| Reportar un error en un cálculo de la guía | **Revisión de cálculo** |
| Proponer un paso o una etapa nueva (termoquímica, O-rings, tornillos, mecanizado…) | **Nuevo paso de diseño** |
| Sugerir una mejora de la página | **Error o mejora** |

Un **issue** es una conversación sobre un tema. Se abre en la pestaña *Issues → New issue*.

### Proponer preguntas, términos del glosario o calculadoras

Al final de cada paso de **Carcasa** hay un bloque *Comprueba lo que entendiste*. Su contenido está en `aprendizaje/05_carcasa.md`, en texto simple, y cualquiera lo puede mejorar:

1. En la página, pulsa **"¿Se te ocurre una pregunta mejor? Propónla"**. GitHub abre el archivo para editarlo.
2. Copia el formato de una pregunta que ya exista.
3. Guarda con **Propose changes** y abre el pull request.

Una buena pregunta de repaso:
- no se responde copiando un número del texto: pide **razonar** (qué pasa si cambia algo, por qué se eligió así);
- tiene opciones incorrectas que son **errores que alguien cometería de verdad**, y cada una explica por qué es un error;
- usa solo lo que se calculó hasta ese paso.

Para agregar el mismo bloque a otro documento, crea `aprendizaje/<mismo nombre del .md>`. El formato completo está explicado al principio de `scripts/aprendizaje.py`.

---

## 7. Para la líder técnica: cómo revisar

1. Lee la tabla de la comprobación automática. **ERROR** y **FALTA** bloquean; **REVISAR** es para conversar.
2. Revisa el documento con la lista del pull request: hoja dividida, nada hacia adelante, términos explicados.
3. Comenta en las líneas concretas (*Files changed*, el **+** junto a la línea). Pregunta antes de corregir: la meta es que aprendan.
4. Aprueba con *Review changes → Approve* y une el PR con **Squash and merge** o **Merge**. La autora queda en el historial.
5. Al unir, la automatización regenera las páginas del sitio.
