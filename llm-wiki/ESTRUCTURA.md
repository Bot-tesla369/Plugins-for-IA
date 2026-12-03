# 🗂️ Estructura y cuidados

El marketplace está orientado a Codex. Las comprobaciones están en el [Registro](REGISTRO.md).

## Mapa

```txt
.
├── .gitignore                        Excluye dictionary.csv y temporales
├── AGENTS.md                         Instrucciones: consultar y mantener esta wiki
├── CLAUDE.md                         Importa las instrucciones compartidas
├── README.md                         Guía de uso, instalación y actualización
├── .agents/
│   ├── plugins/marketplace.json      Catálogo de Codex (generado)
│   └── skills/                       Skills sueltas del repositorio
├── llm-wiki/                         Continuidad del proyecto
├── plugins/
│   ├── AMOLED-Compose-Kit/           Diseño AMOLED Compose M3, revisión UI e iconos adaptativos
│   ├── Android-APK-Forge/            Toolchain Android, auditoría API 34–36/HyperOS, scripts Python y tests
│   ├── Android-System-Roles/         Roles de sistema (DIALER, SMS, InCallService, FGS, overlays)
│   ├── Learning-with-Brain/          Vocabulario y Anki: skills, Python, diccionarios
│   └── Plugin-with-Brain/            Diseño de plugins, skills y agentes: solo Markdown
└── scripts/actualizar_catalogo.py    Genera el catálogo
```

## Plugins

| Plugin | Versión | Manifiestos | Contenido | Pruebas |
| --- | --- | --- | --- | --- |
| `amoled-compose-kit` | 0.1.0 | `plugin.json` y `.codex-plugin/` | 3 skills, 1 referencia | Sin pruebas propias |
| `android-apk-forge` | 0.1.0 | `plugin.json` y `.codex-plugin/` | 4 skills, 2 scripts, 1 referencia | `unittest` (`tests/test_cli.py`) |
| `android-system-roles` | 0.1.0 | `plugin.json` y `.codex-plugin/` | 4 skills, 1 referencia | Sin pruebas propias |
| `learning-with-brain` | 0.2.0 | `plugin.json` | 4 skills, 2 scripts | `unittest` |
| `plugin-with-brain` | 0.1.1 | `plugin.json` y `.codex-plugin/` | 4 skills | Sin pruebas propias |

- AMOLED Compose Kit: `amoled-theme-tokens`, `compose-review` y `adaptive-icon-generator`.
- Android APK Forge: `android-doctor`, `apk-build-verify`, `android-compat-audit` y `apk-scaffold` (más `scripts/android_doctor.py` y `scripts/apk_inspect.py`).
- Android System Roles: `telecom-dialer`, `overlay-floating-ui`, `system-notifications` y `telephony-sms-check`.
- Learning: `chat-vocabulary`, `film-vocabulary` (también canciones) y `book-vocabulary` preparan el material; `prepare-anki-cards` concentra exclusión, conteo, traducción y CSV.
- Plugin with Brain: `analyze-sources`, `skill`, `agents` y `plugin`.

## Cambiar un plugin

```txt
[Editar] → ¿Cambia el comportamiento?
           ├── Sí → [Subir version] → [Generador] → [Probar] → [Commit y push] → [Actualizar en Codex]
           └── No → [Probar] → [Commit y push]
```

Desde la raíz:

```bash
python3 scripts/actualizar_catalogo.py
```

```bash
(cd plugins/Learning-with-Brain && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests)
```

Para probar la carga sin tocar la configuración propia, usar el CLI de Codex con un `CODEX_HOME` temporal: añadir la carpeta como marketplace e instalar cada plugin.

## ⚠️ A tener en cuenta

### Manifiestos y catálogo

- No editar a mano `marketplace.json`: el generador lo reemplaza.
- Fuente de cada manifiesto: `plugin.json` en la raíz; si falta, `.codex-plugin/plugin.json`.
- El generador no sincroniza manifiestos. En Plugin with Brain la versión se cambia a mano en `plugin.json`, `.codex-plugin/plugin.json` y su README.
- Toda carpeta visible de `plugins/` necesita manifiesto; una sola inválida detiene toda la generación.
- La categoría (`Productivity`) y el nombre del marketplace están fijos en el script.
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
- No hay licencia general. `plugin-with-brain` declara `UNLICENSED`; `learning-with-brain` no declara ninguna.
- `.gitignore` excluye `dictionary.csv` y temporales; no cubre otros datos personales. Revisar `git status` antes de cada commit.
- No hay integración continua: ejecutar las pruebas a mano.
- Lo retirado del repositorio sigue visible en el historial de Git.

## Desajustes detectados (sin corregir)

| Dónde | Desajuste |
| --- | --- |
| Manifiestos de Learning | Sin campo `license`; falta decidir cuál. Incluye datos con licencias propias. |
