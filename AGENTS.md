<!-- reflex managed begin (do not edit inside this block; add custom content outside the markers) -->
# Agents

This project uses the **Reflex agent skills** � up-to-date knowledge for building full-stack Python web apps with [Reflex](https://reflex.dev). Install them first, then use them as described below.

## Installing the Skills

Before working on this project, make sure the Reflex skills are available to you.

### Claude Code

If the skills are not already available, install them yourself by running these shell commands:

```bash
claude plugin marketplace add reflex-dev/agent-skills
claude plugin install reflex@reflex-agent-skills
```

Newly installed plugins load on the next session. After installing, tell the user to restart the session so the skills auto-load; until then, read the skill files directly from `~/.claude/plugins/` when you need them.

### Other agents (Cursor, OpenCode, Codex, Pi)

```
npx skills add reflex-dev/agent-skills
```

Or clone https://github.com/reflex-dev/agent-skills and copy the `skills/` folders into your agent's skill directory (see the repo README for paths).

### Verifying

Before writing or editing any Reflex code, confirm these three skills are available: `reflex-docs`, `setup-python-env`, and `reflex-process-management`. If they are not, STOP and run the install step above � do not proceed without them.

## Using the Skills

### Reflex documentation

For anything about Reflex APIs � components, state management, events, styling, database, routing, authentication � use the **reflex-docs** skill rather than relying on memory. It carries current, version-accurate docs.

### Initializing a new Reflex project

When starting a new Reflex project or setting up a development environment, you **must** follow the **setup-python-env** skill before doing anything else.

Do not skip any steps. Do not assume a virtual environment or Reflex is already available � always verify first by following the skill's instructions in order.

After the environment is ready and Reflex is installed, run:

```bash
reflex init
```

Then proceed with the user's request.

### Managing a Reflex process

When you need to compile, run, reload, or debug a Reflex application, follow the **reflex-process-management** skill for the correct sequence and error investigation steps.
<!-- reflex managed end -->

# AGENTS.md — Proyecto Web Reflex + uv

## Stack y Entorno (Reglas Estrictas)
- **Gestor de paquetes y entornos:** Usa EXCLUSIVAMENTE `uv`.
  - Instalar dependencias: `uv add <paquete>` o `uv sync`.
  - Ejecutar comandos Python o Reflex: `uv run <comando>` (ej. `uv run reflex run`).
  - **PROHIBIDO:** Sugerir o ejecutar `pip`, `pip install`, `poetry`, `conda` o `python -m venv` directamente sin `uv`.
- **Lenguaje:** Python 3.13+. Usa `pathlib.Path` en lugar de `os.path` y *type hints* nativos (`list[...]`, `dict[...]`, `str | None`).
- **Framework:** Reflex (Python full-stack web). Antes de asumir APIs o componentes de Reflex, revisa los archivos existentes o la documentación de referencia (`llms.txt` / docs locales si están presentes).

## Arquitectura Típica del Proyecto
- `rxconfig.py`: Configuración principal de Reflex (nombre de app, puertos, plugins/entorno).
- `<my_rutina_app>/`: Código fuente de la aplicación.
  - `<my_rutina_app>.py`: Punto de entrada, definición de `app = rx.App(...)` y registro de rutas/páginas.
  - `state.py` (o subpaquete `states/`): Clases que heredan de `rx.State` (variables reactivas y *event handlers*).
  - `pages/`: Vistas o rutas de la aplicación.
  - `components/`: Componentes UI reutilizables (`rx.Component` o funciones que retornan componentes `rx.*`).
- `assets/`: Archivos estáticos (imágenes, CSS, fuentes, íconos) servidos desde `/<archivo>`.

## Convenciones de Reflex
- **Estado (`rx.State`):**
  - Mantén los *event handlers* enfocados y tipados.
  - Evita mutaciones implícitas difíciles de rastrear; actualiza estados de forma explícita y clara.
  - Si un cálculo depende de variables del estado, usa propiedades computadas (`@rx.var`) cuando corresponda.
- **Componentes y UI:**
  - Usa componentes nativos de `rx.*` (`rx.box`, `rx.vstack`, `rx.hstack`, `rx.text`, `rx.button`, `rx.table`, etc.) de forma modular.
  - Al integrar estilos o temas, mantén coherencia con el estilo general del proyecto (evita mezclar patrones inconsistentes sin motivo).
  - No uses HTML crudo o JS externo si existe un equivalente limpio en Reflex, salvo que sea estrictamente necesario y esté justificado.
- **Rutas y navegación:** Respeta las rutas definidas en las páginas y evita enlaces rotos o nombres de estado duplicados entre clases de `State`.

## Reglas de Edición y Respuesta
- **Cambios acotados:** Edita únicamente los archivos necesarios para la tarea solicitada. No reescribas módulos completos ni borres comentarios o lógica existente que no esté relacionada.
- **Revisión antes de concluir:** Verifica imports, nombres de variables de estado enlazadas a la UI y compatibilidad con Reflex antes de dar por terminado un cambio.
- **Archivos ignorados:** Nunca leas ni modifiques `.venv/`, `__pycache__/`, `.web/`, ni archivos sensibles como `.env`.
- **Idioma y estilo:** Responde en español, de forma directa, técnica y concisa, sin relleno innecesario.