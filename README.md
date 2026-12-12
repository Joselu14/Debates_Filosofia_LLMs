# Debates entre IAs para hacer filosofía

**¡Hola! Qué bueno que estés aquí.** Si te da curiosidad usar inteligencia artificial para hacer filosofía y no sabes por dónde empezar, este material es para ti.

Es el material del taller del 12 de diciembre de 2026, preparado por [Joselu Cabrera Guillermo](https://joselu14.github.io/) (doctorado en Filosofía, Duke University). Es el primer avance del proyecto de herramientas de IA para filosofía que anuncio en [mi página](https://joselu14.github.io/toolkit.html).

La idea en una frase: en lugar de preguntarle algo a **un** modelo de lenguaje y creerle, se pone a **dos** a construir y criticar el mismo argumento, y después **una persona revisa** lo que salió.

> Que dos modelos coincidan no hace verdadera una conclusión. Es el punto de partida de la revisión, no el final.

No hace falta saber programar, ni lógica formal, ni haber usado una terminal para empezar. Puedes ir a tu ritmo, saltarte lo que no te interese y preguntar todo lo que quieras.

## Elige tu ruta

| Si tienes... | Haz esto | Tiempo aproximado |
|---|---|---|
| Solo un navegador y dos asistentes de IA (sirven los planes gratuitos) | [Un debate sin instalar nada](guias/1-debate-sin-instalar.md) | 20 a 40 minutos |
| Planes de pago de Claude y de ChatGPT, y ganas de usar la terminal | [La skill Consensus de Branden Fitelson](guias/2-consensus-skill.md) | Una tarde la primera vez |
| Un argumento tuyo ya trabajado que quieres convertir en artículo | [Deep Drafter de Simon Goldstein](guias/5-deep-drafter.md) | Varias sesiones |

Si nunca has usado estas herramientas más allá de conversar con un chatbot, empieza por [lo mínimo sobre modelos de lenguaje](guias/0-conceptos.md).

## Deja que tu propia IA te guíe

Descarga este repositorio (botón verde **Code**, luego **Download ZIP**), adjunta el archivo [`PARA-TU-IA.md`](PARA-TU-IA.md) a tu asistente y escribe:

```text
Lee este archivo y guíame paso a paso. Primero pregúntame qué tengo instalado y qué quiero hacer.
```

Si usas Claude Code o Codex, basta con abrir la carpeta: leen las instrucciones solos.

## Qué hay aquí

| Carpeta o archivo | Contenido |
|---|---|
| [`guias/`](guias/) | Lo mínimo sobre modelos de lenguaje y seis guías cortas, numeradas |
| [`plantillas/`](plantillas/) | Textos para copiar y pegar: la lista antes de lanzar, la pregunta, el debate manual, la revisión y la declaración de uso de IA |
| [`ejemplos/00-practica`](ejemplos/00-practica/) | **Para empezar:** preguntas de epistemología, lenguaje, mente e idealismo alemán |
| [`ejemplos/01-cuatro-apuestas`](ejemplos/01-cuatro-apuestas/) | Ejemplo formal del taller: cuatro elecciones razonables que ninguna probabilidad explica |
| [`ejemplos/02-actualizar-y-acertar`](ejemplos/02-actualizar-y-acertar/) | Opcional y formal: ¿aprender algo cierto puede alejarte de la verdad? |
| [`ejemplos/03-confirmacion`](ejemplos/03-confirmacion/) | Opcional y formal, con respuesta conocida |
| [`diapositivas/`](diapositivas/) | Las diapositivas del taller (PDF, código de Beamer y bibliografía en `.bib`) |
| [`DECLARACION.md`](DECLARACION.md) | Cómo se usó IA para preparar este material |
| [`CREDITOS.md`](CREDITOS.md) | De quién es cada cosa |

## Hasta dónde pueden llegar

Tres casos para abrir el apetito:

- **Metafísica.** Branden Fitelson está formalizando en Isabelle la lógica de orden superior de Andrew Bacon y Cian Dorr, con ayuda de Claude y Codex: [hom-isabelle](https://github.com/fitelson/hom-isabelle) (en curso).
- **Causalidad.** [DoSAT](https://fitelson.org/DoSAT/), también de Fitelson, responde en el navegador preguntas sobre causas siguiendo el cálculo *do* de Judea Pearl ([código](https://github.com/fitelson/DoSAT)).
- **Publicación.** Simon Goldstein publicó en *Philosophy & Public Affairs* un [artículo escrito en su mayor parte por Claude](https://philpapers.org/rec/GOLEAT-14). Después, la revista [dejó de aceptar textos así](https://dailynous.com/2026/08/24/after-experiment-journal-decides-to-prohibit-ai-authored-content/).

## Antes de usarlo

- Lo que escribas o adjuntes se envía a las empresas que ofrecen los modelos. No subas material privado ni textos inéditos de otras personas sin su permiso.
- La skill Consensus gasta el límite de uso de tu plan de pago. Los agentes pueden leer archivos y ejecutar programas según los permisos que les des. Lee [privacidad, costos y honestidad](guias/6-privacidad-costos-honestidad.md).
- Las herramientas cambian rápido. Las instrucciones se contrastaron con la documentación disponible el 10 y 11 de diciembre de 2026, pero no se ensayaron en una computadora recién preparada. Si algo difiere, manda la documentación oficial.

## Licencia

Textos: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Código (`*.py` y `*.tex`): MIT. Ver [`LICENSE`](LICENSE). Las herramientas que se explican aquí no están copiadas en este repositorio: se enlazan, y cada una tiene su autor y su licencia.
