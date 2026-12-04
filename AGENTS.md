# 🧭 Instrucciones del proyecto

Equipo: Fedora Linux + KDE Plasma. Repositorio: `~/GitHip/Plugins for IA/` (la ruta lleva espacio: cítala siempre entre comillas).

## Rutas

| Ruta | Qué es | Qué hacer |
| --- | --- | --- |
| `.agents/skills/<skill>/` | Fuente única de cada skill (`SKILL.md` + `references/`, `templates/`, `scripts/`) | Crear, modificar y mejorar skills aquí |
| `skills/<skill>.zip` | Paquete generado de cada skill | No editar. Subirlo a Claude Desktop (chat) |
| `~/.claude/skills/<skill>` | Enlace simbólico a `.agents/skills/<skill>` | Lo usan Claude Code CLI y la pestaña Code de Claude Desktop |
| `~/.claude/skills/synced/` | Skills de la cuenta, gestionadas por la app | No tocar |
| `~/.gemini/config/skills/<skill>` | Enlace simbólico a `.agents/skills/<skill>` | Lo usa Antigravity CLI (`agy`) de forma global |
| `scripts/empaquetar_skills.py` | Generador de los ZIP | Ejecutar tras cada cambio |
| `Wiki/README.md`, `Wiki/REGISTRO.md` | Guía y historial | Leer al empezar, actualizar al cerrar |

## Flujo de trabajo

1. Al empezar: lee [Wiki/README.md](Wiki/README.md).
2. Edita solo en `.agents/skills/<skill>/`. El `name` del frontmatter de `SKILL.md` debe coincidir con el nombre de la carpeta.
3. Valida: `bash .agents/skills/creator-skill/scripts/validar_skill.sh .agents/skills/<skill>`.
4. Empaqueta: `python3 scripts/empaquetar_skills.py` y comprueba con `unzip -l skills/<skill>.zip`.
5. Skill nueva: enlázala en Claude (`ln -s "$PWD/.agents/skills/<skill>" ~/.claude/skills/<skill>`) y en Antigravity CLI (`ln -s "$PWD/.agents/skills/<skill>" ~/.gemini/config/skills/<skill>`). Skill retirada: borra su carpeta, su ZIP y sus enlaces en `~/.claude/skills/` y `~/.gemini/config/skills/`.
6. Al cerrar: actualiza `Wiki/README.md` si cambia la estructura o el funcionamiento, añade una entrada fechada a `Wiki/REGISTRO.md`, haz commit y `git push` a GitHub (`origin`, autenticado con `gh` y el llavero de KDE).

## Reglas de Fedora KDE

- Ventanas de prueba (navegadores, emuladores, terminales): solo en el escritorio virtual **Claude** de KWin, según `~/.claude/CLAUDE.md`. Si no se puede garantizar, prueba sin interfaz e indica lo pendiente.
- No versiones `.directory` (metadatos de Dolphin, ya en `.gitignore`).
- Usa `python3`, `git` y `gh` del sistema; no instales paquetes con `dnf` sin pedirlo.
