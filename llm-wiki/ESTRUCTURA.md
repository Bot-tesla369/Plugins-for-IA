# 🗂️ Estructura y cuidados

Análisis del 2026-11-29 sobre el commit `18f5174`. Las comprobaciones están en el [Registro](REGISTRO.md).

## Mapa

```txt
.
├── AGENTS.md                         Instrucciones: consultar y mantener esta wiki
├── README.md                         Guía de uso, instalación y actualización
├── .agents/
│   ├── plugins/marketplace.json      Catálogo ChatGPT/Codex (generado)
│   └── skills/creator-skill/         Skill suelta de prueba (copia única)
├── .claude/skills/creator-skill      Enlace simbólico a la anterior
├── .claude-plugin/marketplace.json   Catálogo Claude (generado)
├── llm-wiki/                         Continuidad del proyecto
├── plugins/
│   ├── Learning-with-Brain/          Vocabulario y Anki: skills, Python, diccionarios
│   ├── Plan-Usage/                   Mod de Claude Code (TypeScript/TSX)
│   └── Plugin-with-Brain/            Diseño de plugins, skills y agentes: solo Markdown
└── scripts/actualizar_catalogo.py    Genera catálogos y manifiestos de Claude
```

## Plugins

| Plugin | Versión | Plataformas en el catálogo | Contenido | Comprobación local |
| --- | --- | --- | --- | --- |
| `learning-with-brain` | 0.2.0 | Claude, ChatGPT y Codex | 4 skills, 2 scripts | `unittest` |
| `plugin-with-brain` | 0.1.1 | Claude, ChatGPT y Codex | 4 skills | `claude plugin validate` |
| `plan-usage` | 0.1.0 | Solo Claude Code | 1 mod, comando `/uso` | `claude plugin test` |

- Learning: `chat-vocabulary`, `film-vocabulary` (también canciones) y `book-vocabulary` preparan el material; `prepare-anki-cards` concentra exclusión, conteo, traducción y CSV.
- Plugin with Brain: `analyze-sources`, `skill`, `agents` y `plugin`.

## Cambiar un plugin

```txt
[Editar] → ¿Cambia lo que recibe quien lo instala?
           ├── Sí → [Subir version] → [Generador] → [Probar] → [Commit y push] → [Actualizar en cada app]
           └── No → [Probar] → [Commit y push]
```

Desde la raíz:

```bash
python3 scripts/actualizar_catalogo.py
```

```bash
(cd plugins/Learning-with-Brain && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests)
```

```bash
claude plugin test plugins/Plan-Usage
```

```bash
claude plugin validate .
```

## ⚠️ A tener en cuenta

### Manifiestos y catálogos

- No editar a mano los dos `marketplace.json`: el generador los reemplaza.
- Fuente de cada manifiesto: `plugin.json` en la raíz; si falta, `.codex-plugin/plugin.json`; si faltan ambos, `.claude-plugin/plugin.json` (plugin solo de Claude).
- El generador copia a `.claude-plugin/` solo `name`, `version`, `description` y `license`. Borrar un campo en el origen no lo borra en la copia.
- No sincroniza `.codex-plugin/`. En Plugin with Brain la versión se cambia a mano en `plugin.json`, `.codex-plugin/plugin.json` y su README.
- Toda carpeta visible de `plugins/` necesita manifiesto; una sola inválida detiene toda la generación.
- La categoría (`Productivity`), el nombre del marketplace y el propietario están fijos en el script.
- Renombrar un plugin o una skill rompe instalaciones y enlaces; `film-vocabulary` conserva su nombre a propósito.

### Diccionarios (Learning with Brain)

- Ocupan unos 59 MB. No hay Git LFS: cada versión nueva de un binario engorda el historial.
- El código lee los dos `*.src.tar.xz` y `wordnet-significados-sinonimos-antonimos.txt`; las skills consultan además el PDF de modismos. **No borrar ese TXT**.
- StarDict, el XML de WordNet y los `*-consulta.txt` (unos 26 MB) son formatos alternativos que el código no lee.
- Los README vacíos de FreeDict vienen así de origen.
- `download-manifest.json` guarda URL y SHA-256; Roget y Webster figuran como descargas fallidas y no están incluidos.
- Conservar licencias y atribuciones: CC BY-SA 3.0, GPL 2.0 o posterior y CC BY 4.0. Detalle en la [referencia de traducción](../plugins/Learning-with-Brain/skills/prepare-anki-cards/references/translation-workflow.md#provenance-and-redistribution).
- `dictionary.csv` es del proyecto de estudio del usuario: nunca dentro del plugin ni publicado.

### Repositorio público

- Todo lo subido es visible, incluida esta wiki: sin credenciales ni datos personales.
- No hay licencia general. `plugin-with-brain` y `plan-usage` declaran `UNLICENSED`; `learning-with-brain` no declara ninguna.
- No hay `.gitignore` ni integración continua: revisar `git status` antes de cada commit y ejecutar las pruebas a mano.
- El README principal usa una ruta absoluta local; en otro equipo hay que cambiarla.

### Skills sueltas y mod

- La skill se edita solo en `.agents/skills/`. El enlace de `.claude/skills/` es relativo; el enlace personal en `~/.claude/skills/` es absoluto y se rompe al mover el repositorio.
- En Windows, Git puede dejar el enlace como un archivo de texto si los enlaces simbólicos están desactivados.
- `creator-skill` aparece duplicada en Claude (local y subida a la cuenta); la copia subida no se actualiza sola.
- `plan-usage` depende de la API de mods de Claude Code: volver a probarlo tras actualizar Claude Code.

## Desajustes detectados (sin corregir)

| Dónde | Desajuste |
| --- | --- |
| [README de Learning](../plugins/Learning-with-Brain/README.md) | Su índice cita `.codex-plugin/plugin.json`, que no existe, y omite `.claude-plugin/`. Requisitos e instalación solo mencionan Codex. |
| [README de Plugin with Brain](../plugins/Plugin-with-Brain/README.md) | Su índice omite `.claude-plugin/`. |
| Manifiestos de Learning | Sin campo `license`. |
