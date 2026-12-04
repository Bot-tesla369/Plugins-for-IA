# 🛠️ Plugins for IA

Skills para Claude Code (CLI), Claude Desktop, Codex y Antigravity CLI, mantenidas en Fedora Linux + KDE Plasma.

| Dónde | Ruta |
| --- | --- |
| Fuentes editables | `Plugins for IA/.agents/skills/<skill>/` |
| ZIP para subir o actualizar | `Plugins for IA/skills/<skill>.zip` |
| Instalación local de Claude | `~/.claude/skills/<skill>` → enlace a la fuente |
| Instalación global de Antigravity CLI | `~/.gemini/config/skills/<skill>` → enlace a la fuente |

## Skills disponibles

| Skill | Cuándo usarla | ZIP |
| --- | --- | --- |
| [`adb-device-inspector`](.agents/skills/adb-device-inspector/SKILL.md) | Inspeccionar un dispositivo Android por ADB en modo de solo lectura. | [Descargar](skills/adb-device-inspector.zip) |
| [`android-unit-test-runner`](.agents/skills/android-unit-test-runner/SKILL.md) | Diseñar y ejecutar pruebas JUnit para lógica de Android. | [Descargar](skills/android-unit-test-runner.zip) |
| [`apk-release-rebrand`](.agents/skills/apk-release-rebrand/SKILL.md) | Cambiar el nombre visible, la versión y el APK de una app conservando su `applicationId`. | [Descargar](skills/apk-release-rebrand.zip) |
| [`creator-skill`](.agents/skills/creator-skill/SKILL.md) | Crear, revisar o mejorar una skill. | [Descargar](skills/creator-skill.zip) |
| [`llm-wiki-sync`](.agents/skills/llm-wiki-sync/SKILL.md) | Actualizar la Wiki con cambios, comprobaciones y metadatos de APK cuando corresponda. | [Descargar](skills/llm-wiki-sync.zip) |
| [`new-project`](.agents/skills/new-project/SKILL.md) | Preparar las instrucciones y la continuidad de un proyecto. | [Descargar](skills/new-project.zip) |
| [`prompt-generator`](.agents/skills/prompt-generator/SKILL.md) | Redactar o mejorar un prompt para otro agente. | [Descargar](skills/prompt-generator.zip) |

## Instalar

**Claude Code CLI y pestaña Code de Claude Desktop** (un enlace por skill; los cambios en la fuente se aplican al instante):

```bash
cd "$HOME/GitHip/Plugins for IA" && for s in .agents/skills/*/; do ln -sfn "$PWD/$s" "$HOME/.claude/skills/$(basename "$s")"; done
```

Comprueba con `claude -p "lista tus skills"` en una sesión nueva. Invoca con `/nombre-de-la-skill` o pidiéndolo en lenguaje natural.

**Chat de Claude Desktop / claude.ai**: Configuración → Capacidades → Skills → Subir skill → elige `skills/<skill>.zip`. Para actualizarla, borra la versión anterior y sube el ZIP nuevo. La app la sincroniza en `~/.claude/skills/synced/` (no editar a mano).

**Codex**: abre el repositorio (lee `.agents/skills/`) e invoca con `$nombre-de-la-skill`. En otro proyecto, extrae el ZIP en su `.agents/skills/`.

**Antigravity CLI (`agy`)**: dentro del repositorio lee `.agents/skills/` automáticamente. Para disponer de todas las skills de forma global en cualquier proyecto (un enlace por skill; los cambios en la fuente se aplican al instante):

```bash
cd "$HOME/GitHip/Plugins for IA" && for s in .agents/skills/*/; do name="$(basename "$s")"; ln -sfn "$PWD/.agents/skills/$name" "$HOME/.gemini/config/skills/$name"; done
```

## Modificar una skill

```bash
cd "$HOME/GitHip/Plugins for IA"
```

```bash
bash .agents/skills/creator-skill/scripts/validar_skill.sh .agents/skills/<skill>
```

```bash
python3 scripts/empaquetar_skills.py
```

Cada ZIP contiene la carpeta de la skill con los archivos que Git reconoce bajo ella (sin enlaces simbólicos). Si retiras una skill, borra su carpeta, su ZIP y sus enlaces en `~/.claude/skills/` y `~/.gemini/config/skills/`.

Reglas de trabajo en [AGENTS.md](AGENTS.md); estructura e historial en la [Wiki](Wiki/README.md).

Proyecto mantenido por `Bot-tesla369`, con asistencia de Claude, Codex y Gemini.
