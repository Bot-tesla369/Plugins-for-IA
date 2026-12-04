# 🛠️ Plugins for IA

Colección de skills para Codex. Edita las fuentes en `Plugins for IA/.agents/skills/` y encuentra un ZIP por skill en `Plugins for IA/skills/`.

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

Abre el repositorio en Codex e invoca una skill por nombre, por ejemplo `$new-project`. Para llevarla a otro proyecto de Codex, extrae su carpeta completa en el directorio `.agents/skills/` del proyecto de destino.

## Regenerar los ZIP

Después de editar una skill, ejecuta desde la raíz del repositorio con Python 3.9 o posterior y Git.

```bash
python3 scripts/empaquetar_skills.py
```

Cada ZIP incluye la carpeta de la skill con su `SKILL.md` y los recursos que Git reconoce bajo ella. Si retiras una skill, elimina también su ZIP correspondiente.

Las instrucciones de mantenimiento y la estructura están en la [Wiki](Wiki/README.md).

Proyecto mantenido por `Bot-tesla369`, con asistencia de Claude, Codex y Gemini.
