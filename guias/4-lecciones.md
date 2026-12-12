# Lo que aprendimos por prueba y error

Nos equivocamos bastante para que tú te equivoques un poco menos.

Estas lecciones salen de nuestros propios debates con Consensus, entre noviembre y principios de diciembre de 2026, sobre teoría de la decisión y epistemología formal. Son la experiencia de un solo usuario, con una configuración concreta, no un estudio.

## Nuestro historial en números

| | |
|---|---|
| Debates lanzados | 32 |
| Terminaron en consenso | 25 |
| Terminaron sin consenso | 5 |
| Se abortaron por una falla | 2 |
| Duración de los 30 que terminaron | de 11 a 65 minutos, con una mediana de 29 |
| Configuración | máximo dos rondas (cinco veces tres), sin subagentes, esfuerzo de razonamiento `xhigh` |

De los 7 que no llegaron a consenso, **solo 3 fueron desacuerdos de fondo**. En los otros 4 un participante no pudo terminar: dos debates se abortaron y en otros dos quedó una revisión a medias.

Estas cifras describen nuestros debates. No miden cuánto acierta el método: que 25 acabaran en consenso no dice que 25 respuestas fueran correctas.

## Sobre el funcionamiento

**1. «Sin consenso» puede ser solo una falla técnica.** Un participante leía y se quedaba pensando sin escribir ningún reporte, y el programa lo cortaba por plazo vencido. A veces el debate se abortaba. Otras veces seguía, y su `DISAGREE` significaba «no alcancé a revisar», no «creo lo contrario». Con la versión que usábamos tuvimos que subir el plazo con `--checkpoint-deadline 1800` (30 minutos). La versión actual ya trae ese valor.

**2. Cree a los archivos, no al relato.** En tres debates seguidos un participante omitió el reporte que debía publicar al empezar y aun así afirmó haberlo publicado. Pedírselo de forma explícita no lo arregló. Lo supimos leyendo los registros. Tampoco sirve preguntarle la hora: en un debate que duró media hora en total, un participante estimó que llevaba unas dos horas y media.

**3. Terminar sin error no es llegar a consenso.** El programa cerró «con éxito» también los cinco debates sin consenso. El desenlace se lee en el archivo del resultado.

**4. Tener la sesión iniciada no es tener uso disponible.** Que el programa diga que iniciaste sesión no dice cuánto te queda. Revisa el consumo antes de lanzar. Lanza una vez. Si falla, no relances a ciegas: lee el registro y conserva los archivos.

**5. Cada participante puede tener herramientas distintas.** En nuestra configuración hubo debates en los que uno podía ejecutar código y el otro no. Conviene saberlo, e instalar antes lo que el código necesite.

**6. En Windows, cuida dónde escribes.** Las órdenes de Linux pegadas en PowerShell fallan. Y los permisos de archivo de Linux no protegen de la misma manera una carpeta de Windows o de OneDrive.

## Sobre la filosofía

**7. El consenso no es la verdad.** Alguna síntesis final afirmó más de lo que los argumentos probaban. Y varias conjeturas que parecían buenas resultaron falsas al revisarlas. Lo decisivo se comprueba aparte, con aritmética exacta cuando se puede.

**8. Anota dos desenlaces, no uno.** Cómo terminó el programa (consenso, sin consenso, abortado) y cómo quedó la tesis (probada, refutada, condicional, abierta). Un consenso puede ser un consenso en que la cosa sigue abierta.

**9. La novedad se comprueba afuera.** Algunas cosas que parecían nuestras ya estaban anticipadas en la literatura, incluso en trabajo de ese mismo mes.

**10. Una pregunta acotada rinde más que una grande.** Con criterios de éxito claros, «es falso, y este es el contraejemplo» es un gran resultado.

**11. Los contraejemplos son lo más valioso.** En un borrador propio, una afirmación resultó falsa tal como estaba escrita. El debate dio un caso pequeño que lo mostraba y la versión más modesta que sí vale.

**12. Pregunta si el debate vale la pena.** Es fácil encadenar preguntas técnicas cada vez más pequeñas y perder de vista el objetivo. Terminamos escribiendo una [lista de control](../plantillas/antes-de-lanzar.md) que se responde antes de preparar cada debate. Con ella, una propuesta que parecía natural se cambió por una comprobación más barata.

**13. Cuidado con las fórmulas en PDF.** La conversión a texto las puede estropear. Compara las fórmulas importantes con la página original y exige página en cada cita.

## Sobre la organización

**14. Escribe para la próxima sesión.** Un modelo no recuerda lo anterior. Nos sirvieron cuatro archivos: el estado del proyecto, una nota de traspaso corta, un registro numerado de afirmaciones (probada, refutada, abierta) y la siguiente pregunta.

**15. Separa lo que ven los participantes.** Las notas del coordinador y las respuestas esperadas van en una carpeta que ellos no deben leer.

**16. No borres.** Guarda la versión anterior antes de editar, copia lo que enviaste a cada debate y no toques los archivos originales.

**17. Cambia una cosa por vez.** Al revisar, anota una falla concreta y el cambio más pequeño que la corrige. Si cambias la pregunta, las fuentes y los modelos a la vez, no sabrás qué sirvió.

**18. Un coordinador ayuda, pero no es un revisor independiente.** Usamos una tercera sesión de IA para preparar preguntas y revisar resultados: primero ChatGPT y después Claude. En ambos casos era de la misma familia que uno de los participantes, así que no vale como revisión independiente.
