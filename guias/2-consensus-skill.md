# La skill Consensus de Branden Fitelson

La primera instalación puede intimidar un poco. Tómala con calma, un paso a la vez, y si algo falla no es culpa tuya: copia el mensaje de error y pídele a tu asistente que te lo explique.

Consensus automatiza el debate entre **Claude Code** y **Codex**: reparte los turnos, exige que cada uno termine con un veredicto, guarda todo y se detiene cuando dos reportes seguidos están de acuerdo, cuando el debate se traba o cuando se acaban las rondas.

Fuente oficial, que manda sobre esta guía: https://github.com/fitelson/consensus-skill (comprobado en la versión `dc7fc85`, del 1 de diciembre de 2026).

## Qué necesitas

- **Mac o Linux.** En Windows, usa WSL (ver abajo). Es lo que hacemos nosotros.
- Python 3.8 o posterior y Git.
- **Claude Code** con sesión iniciada. Requiere un plan de pago de Claude: el gratuito no lo incluye.
- **Codex** (línea de comandos) con sesión iniciada en una cuenta de OpenAI que tenga acceso a Codex.

> Las órdenes que descargan un instalador (`curl ... | bash`) ejecutan un programa de internet en tu computadora. Cópialas solo de las páginas oficiales.

## Paso 0. Solo en Windows

Abre PowerShell **como administrador** y ejecuta:

```powershell
wsl --install
```

Reinicia, abre la aplicación **Ubuntu** y crea tu usuario. **Todo lo que sigue se escribe en Ubuntu, no en PowerShell.**

## Paso 1. Instalar los dos agentes

```bash
sudo apt update && sudo apt install -y git curl python3   # solo en Ubuntu
curl -fsSL https://claude.ai/install.sh | bash
curl -fsSL https://chatgpt.com/codex/install.sh | sh
```

Cierra la ventana, vuelve a abrirla e inicia sesión. Cada orden te lleva al navegador:

```bash
claude            # sigue las indicaciones y luego sal con /exit
codex login
```

Comprueba que quedaron conectados:

```bash
claude auth status --text
codex login status
```

## Paso 2. Instalar Consensus

```bash
CONSENSUS_REPO="$HOME/consensus-skill"
git clone https://github.com/fitelson/consensus-skill.git "$CONSENSUS_REPO"
cd "$CONSENSUS_REPO"
chmod +x scripts/consensus scripts/test_consensus.py
mkdir -p ~/.codex/skills ~/.claude/skills ~/.local/bin
ln -s "$CONSENSUS_REPO" ~/.codex/skills/consensus
ln -s "$CONSENSUS_REPO" ~/.claude/skills/consensus
ln -s "$CONSENSUS_REPO/scripts/consensus" ~/.local/bin/consensus
export PATH="$HOME/.local/bin:$PATH"
```

Para que la última línea quede fija, agrégala al final de `~/.bashrc` (en Mac, `~/.zshrc`).

## Paso 3. Comprobar sin gastar uso

```bash
python3 "$HOME/consensus-skill/scripts/test_consensus.py"   # pruebas sin conexión
consensus --resolve-models                                  # qué modelos usará
consensus --help
```

Ninguna de las tres llama a los modelos.

## Paso 4. Tu primer debate

Revisa antes cuánto uso te queda: escribe `/usage` dentro de Claude Code y `/status` dentro de Codex.

```bash
git clone https://github.com/Joselu14/Debates_Filosofia_LLMs.git ~/debates-ia
mkdir -p ~/mis-debates/practica-01 && cd ~/mis-debates/practica-01
cp ~/debates-ia/ejemplos/00-practica/pregunta-mente.txt pregunta.txt   # o la de tu área

consensus --quiet --max-rounds 2 \
  --save resultado.md \
  --progress progreso.md \
  < pregunta.txt
```

Usa una carpeta nueva para cada intento y copia ahí lo que vas a enviar. Así sabrás siempre qué leyó cada debate.

Qué hace cada parte:

| Parte | Efecto |
|---|---|
| `--max-rounds 2` | Como máximo dos rondas. Sin esto son seis. |
| `--save resultado.md` | El debate y la respuesta acordada. |
| `--progress progreso.md` | Un registro de lo que va pasando. |
| `< pregunta.txt` | La pregunta se lee del archivo. |

Los participantes no pueden usar subagentes salvo que lo pidas con `--subagents`. Nosotros nunca lo pedimos.

Para adjuntar un texto, convierte el PDF y añade `--context`. Cada archivo adjunto así viaja en **todos** los turnos, así que adjunta solo lo necesario:

```bash
pdftotext -layout articulo.pdf articulo.txt     # de la herramienta Poppler
consensus --quiet --context articulo.txt \
  --save resultado.md --progress progreso.md < pregunta.txt
```

Los participantes pueden leer archivos de tu computadora si sus permisos lo permiten. Lanza cada debate desde una carpeta aparte, y si la respuesta de un ejercicio está en un archivo cercano, comprueba en los registros que no la hayan abierto.

Un debate puede tardar bastante: los nuestros que terminaron duraron de 11 a 65 minutos, con una mediana de 29. No dejes que la computadora se suspenda.

**Si usas Windows:**

- Escribe `explorer.exe .` en Ubuntu para abrir la carpeta actual en el Explorador de Windows.
- Tus archivos de Windows se ven desde Ubuntu bajo `/mnt/c/Users/TU-USUARIO/`. Si la ruta tiene espacios, ponla entre comillas.
- El programa intenta proteger sus archivos con permisos de Linux. En una carpeta de Windows o de OneDrive esa protección no es la misma, así que para material delicado trabaja dentro de Ubuntu, como en el ejemplo.

## Modelos y consumo

La versión comprobada usa por defecto `claude-opus-5-5` y `gpt-6.2-sol`, ambos con esfuerzo `xhigh`, que gasta mucho del límite de uso. Para practicar puedes bajarlo en una corrida:

```bash
CONSENSUS_CLAUDE_EFFORT=high CONSENSUS_CODEX_REASONING_EFFORT=high \
  consensus --quiet --max-rounds 2 --save resultado.md --progress progreso.md < pregunta.txt
```

## Qué archivos quedan

| Archivo | ¿Se puede compartir? |
|---|---|
| `resultado.md` | Sí, después de leerlo entero. |
| `progreso.md` y los `*.jsonl` | No sin revisarlos: pueden contener tu texto, rutas de tu computadora y salidas de herramientas. |
| `*.protocol.json` | Revisa antes: describe tu instalación. |

**El programa termina sin error también cuando no hubo consenso.** El desenlace se lee en `resultado.md`.

Para trabajar pruebas, Fitelson publicó además [Proof Craft](https://github.com/fitelson/proof-craft), una guía que los participantes pueden leer antes de escribir una demostración. No convierte el resultado en una prueba verificada por computadora.

## Si algo falla

| Síntoma | Qué mirar |
|---|---|
| `consensus: command not found` | Falta la línea del `PATH` del paso 2. |
| `claude` o `codex` no se encuentran | Cierra y abre la terminal. Revisa el paso 1. |
| Las órdenes dan errores raros en Windows | Estás en PowerShell. Abre Ubuntu. |
| Rechaza un modelo | Tu plan no lo incluye. Elige otro con `CONSENSUS_CLAUDE_MODEL` o `CONSENSUS_CODEX_MODEL`. |
| Se niega a escribir | El archivo de salida ya existe. Usa otro nombre. |
| Se cortó a la mitad | Lee `progreso.md` antes de volver a lanzar, y conserva los archivos. |

Para actualizar la skill:

```bash
cd ~/consensus-skill && git pull --ff-only && python3 scripts/test_consensus.py
```
