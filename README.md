# Marketplace de plugins para Codex

Catálogo personal de plugins para Codex, mantenido en un único repositorio.

## Plugins incluidos

| Plugin | Finalidad |
| --- | --- |
| AMOLED Compose Kit | Sistema de diseño AMOLED negro/carmesí para Jetpack Compose Material 3, revisión de UI/accesibilidad e iconos adaptativos. |
| Android APK Forge | Diagnóstico de toolchain Android, scaffolding Kotlin/Compose, auditoría API 34–36/HyperOS, compilación R8 y verificación binaria de APKs. |
| Android System Roles | Implementación y depuración de roles de sistema (`ROLE_DIALER`, `ROLE_SMS`, `InCallService`, FGS `CallStyle`, overlays y proveedores locales). |
| Learning with Brain | Seleccionar vocabulario en inglés, consultar diccionarios incluidos y preparar tarjetas de Anki. |
| Plugin with Brain | Diseñar, revisar y mejorar plugins, habilidades e instrucciones para agentes de IA. |

## Añadir el marketplace en Codex

En Complementos, abre Añadir → Añadir marketplace de plugins.

### Desde GitHub

- **Origen:** `Bot-tesla369/Plugins-for-IA`
- **Referencia de Git:** `main`
- **Rutas dispersas:** dejar vacío.

También puedes usar como origen la URL completa:

```text
https://github.com/Bot-tesla369/Plugins-for-IA.git
```

El repositorio es público: su descarga por HTTPS no requiere usuario ni contraseña.
No escribas `Bot-tesla369/Plugins-for-IA.git` como nombre abreviado: la aplicación
puede añadir otra terminación y tratar de clonar `Plugins-for-IA.git.git`.
Si aparece un diálogo de credenciales al usar ese origen incorrecto, cancélalo
y vuelve a añadir el marketplace con uno de los dos formatos anteriores.

### Desde la carpeta local

En la misma ventana, selecciona como origen la carpeta raíz de tu copia del
repositorio. Esta opción lee los archivos de esa carpeta.

Después de añadir la fuente, elige e instala los plugins que quieras utilizar.
Añadir el marketplace no instala automáticamente todos sus plugins.

## Skills sueltas (sin plugin)

Cada skill se escribe una sola vez en `.agents/skills/<nombre>/`. Codex las lee al
trabajar dentro de este repositorio. El catálogo instala los plugins de la tabla anterior.

| Skill | Cuándo usarla |
| --- | --- |
| [`adb-device-inspector`](.agents/skills/adb-device-inspector/SKILL.md) | Inspeccionar en solo lectura dispositivos/emuladores Android vía ADB (SDK, HyperOS, roles y logcat filtrado). |
| [`android-unit-test-runner`](.agents/skills/android-unit-test-runner/SKILL.md) | Diseñar y ejecutar pruebas unitarias JUnit JVM para lógica pura Android antes del build release. |
| [`apk-release-rebrand`](.agents/skills/apk-release-rebrand/SKILL.md) | Renombrar de forma atómica el nombre visible y el artefacto `.apk` conservando el `applicationId`. |
| [`creator-skill`](.agents/skills/creator-skill/SKILL.md) | Crear una skill, mejorarla o revisar su `SKILL.md`. |
| [`llm-wiki-sync`](.agents/skills/llm-wiki-sync/SKILL.md) | Sincronizar `llm-wiki/` y notas de entrega con metadatos verificados del APK y resultados de pruebas. |
| [`new-project`](.agents/skills/new-project/SKILL.md) | Inicializar las instrucciones y la continuidad de un proyecto nuevo. |
| [`prompt-generator`](.agents/skills/prompt-generator/SKILL.md) | Redactar o mejorar un prompt para otro agente. |

Para invocar una explícitamente en Codex, usa su nombre con `$`, por ejemplo `$new-project`.

## Estructura

```text
.agents/plugins/marketplace.json   Catálogo generado para Codex
.agents/skills/<skill>/            Skills sueltas
plugins/<plugin>/plugin.json       Manifiesto principal de cada plugin
plugins/<plugin>/.codex-plugin/    Manifiesto nativo de Codex (opcional)
plugins/<plugin>/skills/           Habilidades del plugin
scripts/actualizar_catalogo.py     Generador del catálogo
README.md                          Esta guía
```

En Dolphin, pulsa Ctrl+H para ver las carpetas ocultas `.agents` y `.codex-plugin`.

## Añadir o actualizar plugins

1. Crea o copia cada plugin dentro de `plugins/`.
2. Cada carpeta debe contener `plugin.json` o `.codex-plugin/plugin.json`.
   Si existen ambos, el generador lee primero el manifiesto raíz.
3. El campo `name` debe ser único, en minúsculas y separado por guiones.
4. Desde la raíz del repositorio, ejecuta el generador.

```bash
python3 scripts/actualizar_catalogo.py
```

El generador incluye todas las carpetas válidas de `plugins/` y reemplaza las
entradas del catálogo. No edites sus entradas manualmente si vas a regenerarlo.
Si encuentra un manifiesto inválido o nombres duplicados, no actualiza el catálogo.
No valida por completo la implementación de cada plugin.

5. Revisa los cambios en VS Code, crea un commit y sincroniza con GitHub.
6. Refresca la fuente del marketplace en la aplicación cuando corresponda.
   Para cambios locales, puede ser necesario reiniciar la aplicación y abrir un chat nuevo.

El script no se ejecuta solo, no publica en GitHub ni instala plugins.
Modificar únicamente el contenido de un plugin no suele cambiar su entrada del catálogo.
Si cambias el comportamiento de un plugin, sube su `version` en `plugin.json` y en
`.codex-plugin/plugin.json` si existe.

## Acceso y autenticación

Descargar este repositorio público y publicar cambios son operaciones diferentes.
La descarga pública funciona sin credenciales; subir cambios a GitHub requiere
autenticación con permisos de escritura. Esta configuración no desactiva la
autenticación de tu cuenta ni guarda contraseñas en el repositorio.
Cada plugin o servicio conectado puede tener sus propios requisitos de acceso.

## Colaboradores y asistencia de IA

Proyecto mantenido por `Bot-tesla369`, con
asistencia de **Claude (Anthropic)**, **Codex (OpenAI)** y **Gemini (Google)**.
La asistencia se acredita en los commits correspondientes mediante `Co-authored-by`.

## Licencias

Consulta los avisos y las licencias de cada plugin y de sus recursos.
Que el repositorio sea público no otorga por sí solo una licencia general sobre su contenido.

## Documentación

- [Continuidad del proyecto](llm-wiki/README.md)
- [Crear y mantener un marketplace](https://developers.openai.com/plugins/build/plugins#build-your-own-curated-plugin-list)
- [Registrar y actualizar fuentes](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli)
