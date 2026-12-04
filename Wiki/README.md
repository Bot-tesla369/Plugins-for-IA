# 🧠 Wiki

Guía de mantenimiento en Fedora Linux + KDE Plasma. Uso e instalación: [README del repositorio](../README.md). Reglas: [AGENTS.md](../AGENTS.md).

Solo dos archivos: este (estructura vigente) y el [Registro](REGISTRO.md) (una entrada fechada por cambio relevante, con decisiones y verificaciones). No crees más `.md` aquí ni repitas información entre ambos.

## Estructura

```text
~/GitHip/Plugins for IA/
├── .agents/skills/                    FUENTES: crear, modificar y mejorar aquí
│   ├── adb-device-inspector/SKILL.md
│   ├── android-unit-test-runner/SKILL.md
│   ├── apk-release-rebrand/SKILL.md
│   ├── creator-skill/
│   │   ├── SKILL.md
│   │   ├── references/                 anatomía, checklist, descripción
│   │   ├── scripts/validar_skill.sh    validador de cualquier skill
│   │   └── templates/SKILL.template.md
│   ├── llm-wiki-sync/SKILL.md
│   ├── new-project/
│   │   ├── SKILL.md
│   │   ├── references/tipos-de-sesion.md
│   │   └── templates/                  AGENTS, CLAUDE, memoria y Wiki/
│   └── prompt-generator/
│       ├── SKILL.md
│       ├── references/buenas-practicas.md
│       └── templates/prompt.template.md
├── skills/                             ZIP generados (uno por skill): subir a Claude Desktop
├── scripts/empaquetar_skills.py        .agents/skills/ → skills/*.zip
├── Wiki/
│   ├── README.md                       Estructura (este archivo)
│   └── REGISTRO.md                     Historial
├── .gitignore                          Excluye .directory de Dolphin y temporales
├── AGENTS.md                           Instrucciones para agentes
├── CLAUDE.md                           Importa AGENTS.md
└── README.md                           Uso, instalación y descargas
```

## Fuera del repositorio

```text
~/.claude/
├── CLAUDE.md                           Reglas globales (escritorio virtual «Claude» de KWin)
└── skills/
    ├── <skill> → ~/GitHip/Plugins for IA/.agents/skills/<skill>   Claude Code CLI + Desktop (Code)
    └── synced/                         Skills de la cuenta (chat de Desktop): no tocar

~/.gemini/config/
└── skills/
    └── <skill> → ~/GitHip/Plugins for IA/.agents/skills/<skill>   Antigravity CLI (global)
```

## Ciclo de una skill

| Paso | Dónde | Comando o acción |
| --- | --- | --- |
| Editar | `.agents/skills/<skill>/` | `name` del frontmatter = nombre de la carpeta |
| Validar | raíz | `bash .agents/skills/creator-skill/scripts/validar_skill.sh .agents/skills/<skill>` |
| Empaquetar | raíz | `python3 scripts/empaquetar_skills.py`; revisar con `unzip -l skills/<skill>.zip` |
| CLI y Code | `~/.claude/skills/` | Enlace simbólico; no requiere reinstalar tras editar |
| Antigravity CLI | `~/.gemini/config/skills/` | Enlace simbólico; no requiere reinstalar tras editar |
| Chat de Desktop | Configuración → Capacidades → Skills | Subir `skills/<skill>.zip` (reemplazar la anterior) |
| Publicar | GitHub `Bot-tesla369/Plugins-for-IA` | commit + `git push` (`gh` con llavero de KDE) |
