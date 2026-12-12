# Lo mínimo sobre modelos de lenguaje

Si alguna de estas palabras te suena rara, es normal: casi nadie las aprende en un curso de filosofía. Vamos de a poco.

> La parte sobre contexto, instrucciones, memoria, PREP, evidencia, skills y privacidad resume material de **Jessica A. Nash**, *AI Research Training: Writing, Prompting & Literature*, presentación para el MAD Lab de Duke University (30 de octubre de 2026). Los errores de adaptación son nuestros.

## ¿Qué es un modelo de lenguaje?

La idea es la siguiente. Es un programa entrenado con muchísimo texto para **continuar un texto** de manera probable. Después se lo ajusta para que converse y siga instrucciones.

Si escribes «Pienso, luego…», lo probable es que siga «existo». Con mucho más entrenamiento y contexto, la continuación de una pregunta puede ser un argumento entero.

Dos consecuencias:

- No copia respuestas de una lista de verdades: las compone cada vez. La misma pregunta puede recibir respuestas distintas.
- Suena igual de seguro cuando acierta que cuando inventa.

## Tres fallas que conviene conocer desde el principio

1. **Invención.** Puede producir citas, páginas o libros que no existen.
2. **Complacencia.** Tiende a darte la razón, sobre todo si tu pregunta ya sugiere la respuesta.
3. **Falsa claridad.** Un argumento bien escrito puede tener un paso inválido en medio.

## Modelo, chatbot y agente

| | Anthropic | OpenAI |
|---|---|---|
| El **modelo**, que genera el texto | Claude | GPT |
| El **chatbot**, para conversar | Claude | ChatGPT |
| El **agente**, que trabaja con tus archivos | Claude Code | Codex |

Un agente puede abrir y escribir archivos en tu computadora y ejecutar programas, con los permisos que le des. A diciembre de 2026, Claude Code pide un plan de pago y Codex viene incluido en los planes de ChatGPT, con límites según el plan. Estas cosas cambian rápido.

## El contexto

El modelo responde a partir de su entrenamiento **y** de lo que tiene delante: tu pregunta, los archivos que adjuntaste y la conversación. Eso último es el contexto.

| Con poco contexto | Con contexto |
|---|---|
| «¿Qué es la intencionalidad?» | «Según el pasaje de Brentano que adjunto, ¿qué es la intencionalidad? Cita la línea en que te apoyas.» |

También puedes darle contexto que dure:

- **Instrucciones personalizadas:** cómo quieres que te responda.
- **Memoria:** que recuerde tu área, tus intereses y tus preferencias. Lee de vez en cuando qué recuerda.

## Cómo pedir: PREP

| | Qué decir | Por ejemplo |
|---|---|---|
| **P**ersona | Quién debe ser la IA | «Eres una lectora atenta de filosofía de la mente.» |
| **R**ol | Cuál es la tarea | «Reconstruye el argumento del texto adjunto.» |
| **E**xplícito | Contexto, prioridades y tono | «Separa lo que dice el autor de lo que tú reconstruyes.» |
| **P**arámetros | Extensión, formato, exclusiones | «Una página, premisas numeradas, ninguna cita que no esté en el texto.» |

No es una fórmula mágica. Es una lista para no olvidar lo que un colega necesitaría saber.

## Pide evidencia que puedas revisar

- «Busca en los textos originales o en sitios oficiales.»
- «Copia el pasaje exacto, con página o enlace.»
- «Di en qué fecha lo consultaste.»

Y después, **abre la fuente**. Nash relata un caso instructivo: pidió una tabla con los límites de palabras de varias revistas usando solo sitios oficiales, y para *Ethics* la respuesta dio el límite de los artículos originales sin mencionar las discusiones. ¿Error de la IA o de la pregunta?

## Otras palabras que vas a oír

| Palabra | Qué quiere decir aquí |
|---|---|
| **Skill** | Un paquete de instrucciones, material y a veces programas, para que un agente siga el mismo procedimiento cada vez. Existen para Claude y para Codex. |
| **Terminal** | Una ventana donde das órdenes escribiéndolas. En Mac se llama Terminal. En Windows usaremos Ubuntu (dentro de WSL). |
| **Repositorio** | Una carpeta publicada en GitHub, con su historial. Se puede descargar como ZIP sin saber nada de Git. |
| **Límite de uso** | Lo que tu plan te permite usar en un periodo. Las respuestas largas y los debates gastan mucho. |
| **Debate** | Dos modelos se turnan para construir un argumento y buscarle fallas. |
| **Consenso** | Que los dos terminen aceptando la misma respuesta. No equivale a que sea correcta. |

## ¿Por qué dos modelos?

Un modelo que revisa su propia respuesta suele repetir sus puntos ciegos. Otro, entrenado por otra empresa, ve algunas cosas distintas. Pero comparten muchas fuentes y errores, así que la revisión humana sigue siendo necesaria.

Siguiente: [un debate sin instalar nada](1-debate-sin-instalar.md).
