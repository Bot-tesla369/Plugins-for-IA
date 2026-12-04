# 📝 Registro

## 2026-12-04 (Antigravity CLI)

- Enlazadas las siete skills de `.agents/skills/` en `~/.gemini/config/skills/<skill>` para Antigravity CLI (`agy`): reemplazadas las tres copias antiguas (`creator-skill`, `new-project`, `prompt-generator` del 2026-12-01, con `new-project` desactualizada) y añadidas las cuatro faltantes (`adb-device-inspector`, `android-unit-test-runner`, `apk-release-rebrand`, `llm-wiki-sync`).
- Actualizados `AGENTS.md`, `README.md` y `Wiki/README.md` para documentar la instalación global y el ciclo de mantenimiento de enlaces en Antigravity CLI junto a Claude Code, Claude Desktop y Codex.
- Verificación: 7/7 skills aprobadas por `validar_skill.sh`; `empaquetar_skills.py` confirmó los 7 ZIP al día sin diferencias; 7/7 enlaces en `~/.gemini/config/skills/` resuelven a su `SKILL.md`.

## 2026-12-04 (Fedora KDE y Claude)

- `AGENTS.md`, `README.md` y `Wiki/README.md` reescritos para Fedora KDE: tabla de rutas (fuentes en `.agents/skills/`, ZIP en `skills/`, enlaces en `~/.claude/skills/`), flujo editar → validar → empaquetar → enlazar → registrar → push, e instalación para Claude Code CLI, Claude Desktop y Codex.
- Las siete skills enlazadas en `~/.claude/skills/<skill>` (antes solo `creator-skill`). `~/.claude/skills/synced/` queda sin tocar.
- Verificación: 7/7 skills aprobadas por `validar_skill.sh`; `empaquetar_skills.py` regeneró los 7 ZIP sin diferencias en Git; `claude -p` (CLI 2.1.335) fuera del repositorio listó las 7; la pestaña Code de Claude Desktop las cargó en la sesión. Pendiente: subir los ZIP al chat de Claude Desktop (Configuración → Capacidades → Skills), que requiere hacerlo el usuario.

## 2026-12-04

- El proyecto pasa a trabajar exclusivamente con las siete skills de `.agents/skills/`. Se retiran los plugins, el catálogo, su generador y `dist/`.
- `Wiki/` sustituye a `llm-wiki/`. El README contiene las reglas y el árbol del proyecto. Este registro conserva el historial.
- `scripts/empaquetar_skills.py` genera un ZIP por skill en `skills/`. Las plantillas de continuidad usan la Wiki de dos archivos.
- Verificación: siete skills válidas y detectadas por Codex CLI, siete ZIP reproducibles con 20 archivos idénticos a sus fuentes y 37 enlaces locales válidos.

## 2026-12-03

- Añadidos tres plugins de desarrollo Android APK (`Android-APK-Forge`, `Android-System-Roles` y `AMOLED-Compose-Kit`, todos en `0.1.0` con manifiesto dual `plugin.json` + `.codex-plugin/plugin.json`) y cuatro skills sueltas en `.agents/skills/` (`adb-device-inspector`, `android-unit-test-runner`, `apk-release-rebrand`, `llm-wiki-sync`).
- Regenerado `.agents/plugins/marketplace.json` con `scripts/actualizar_catalogo.py` (5 plugins) y actualizados `README.md`, `llm-wiki/ESTADO.md`, `llm-wiki/ESTRUCTURA.md` y `llm-wiki/DECISIONES.md`.
- Verificación: 5/5 pruebas unitarias de `Android-APK-Forge` (`tests/test_cli.py`), 5/5 pruebas de `Learning-with-Brain`, ejecución real de `android_doctor.py` y `apk_inspect.py` sobre un proyecto y APK release existentes (`aapt2`, `apksigner` y `zipalign` OK), y comprobación sin rutas personales en los archivos nuevos. Pendiente: prueba de activación automática en un chat nuevo de Codex y revisión del PR hacia `main`.

## 2026-12-01

- Reemplazada la prueba de creator-skill por un flujo de autoría y añadidas new-project y prompt-generator. Actualizadas las instrucciones, la wiki y los créditos de Gemini.
- Verificación en la rama: 3/3 skills aprobadas por ambos validadores, 14 casos del script, 44 enlaces locales, 5 pruebas de Learning with Brain y catálogo JSON regenerado sin diferencias. Codex CLI descubre las tres skills. Activación con peticiones naturales pendiente.
- Sustituidas las rutas personales por instrucciones portables y conservado el alias del mantenedor. Verificación: 57 archivos de texto versionados revisados y catálogo reproducido sin diferencias.

## 2026-11-29

- Quitado el marketplace `plugins-ia` de Claude Code en este equipo, a petición del usuario. Verificación: ya no aparece en `claude plugin marketplace list` ni en la configuración de Claude; la de Codex no cambió (mismo SHA-256). El enlace personal de `creator-skill` se conserva.
- Repositorio solo para Codex, a petición del usuario (publicar para Claude vía GitHub no le resultaba práctico sin pasar por la comunidad). Retirados `.claude-plugin/`, `.claude/`, los manifiestos de Claude y el mod `Plan-Usage`; adaptados generador, README, `.gitignore` y wiki. Se conserva el crédito de colaboradores.
- Verificación: Codex CLI 0.171.0-alpha.13.2 con `CODEX_HOME` temporal, sobre una copia, instaló ambos plugins (8 skills) y las listó junto a `creator-skill` en `debug prompt-input`; 5/5 pruebas de Python; generador sin cambios en el catálogo. Sin probar en un chat.
- Sin tocar en este equipo: la instalación de `plugins-ia` en Claude Code ni el enlace personal de `creator-skill`.
- Corregidos los README de Learning y Plugin with Brain (índices, requisitos e instalación) y añadido `.gitignore`. Sin subir versiones: solo cambia documentación. Pendiente: licencia de Learning.
- Verificación: 12 enlaces locales sin roturas; `claude plugin validate` aprobó ambos plugins; generador sin cambios (en una copia); `.gitignore` no excluye archivos versionados.
- Añadido `ESTRUCTURA.md`: mapa, flujo de cambios, cuidados y desajustes sin corregir.
- Verificación sobre `18f5174`: 5/5 pruebas de Python y 1/1 de `plan-usage` (en una copia); generador sin cambios en los catálogos; `claude plugin validate` aprobó los tres plugins y el marketplace; 8 SHA-256 de diccionarios coinciden; `claude plugin list` muestra los tres habilitados. Repositorio público. Codex y las apps: sin comprobar.
- Acceso a GitHub configurado por el usuario con `gh` (resuelve el push pendiente). `main` subido en `8c39b1d`.
- Instalado `plan-usage@plugins-ia` 0.1.0 desde GitHub. Verificación: en una sesión nueva `claude -p`, `/uso` devolvió datos reales. Barras en la app: sin comprobar.
- `git push` sin completar: HTTPS pide credenciales (diálogo de KDE) y GitHub rechazó la clave SSH probada. Pendiente: configurar el acceso, subir `main` e instalar `plan-usage`.
- Comprobado con `claude plugin list`: `learning-with-brain` y `plugin-with-brain` instalados de nuevo.
- Añadido el mod `plugins/Plan-Usage` (solo Claude): barras de uso de 5 horas y semanal, y comando `/uso`. El generador admite ahora plugins exclusivos de Claude.
- Verificación: `claude plugin validate` aprobó (aviso: sin icono); `claude plugin test` 1/1; `claude -p --plugin-dir` mostró con `/uso` datos reales y hora local. Aspecto de las barras en la app: sin comprobar.
- El usuario confirmó que `creator-skill`, subida a mano, ya aparece en su cuenta.
- El usuario reporta que la app de Claude no muestra la skill personal. Creado `creator-skill.zip` en Descargas para subirla a mano (contenido listado y correcto; subida pendiente).
- Enlazada `creator-skill` en `~/.claude/skills/` y generalizada su descripción. Verificación: `claude -p` fuera del repositorio la listó y la invocó. Sin comprobar en la pestaña Skills de la app.
- Marketplace `plugins-ia` registrado de nuevo desde Git; la app ofrece «Agregar a esta computadora» (captura del usuario). Plugins aún sin instalar según `claude plugin list`.
- Quitado de Claude Code el marketplace local `plugins-ia` y sus dos plugins (en la app salían como «Agregado» y seguían locales).
- Verificación: `claude plugin list` y la configuración de Claude ya no los incluyen; la configuración de Codex los conserva.
- Pendiente: reiniciar la app y añadirlos desde la cuenta; sin comprobar.
- Enlazada `.claude/skills/creator-skill` a la skill de `.agents/` (una sola copia).
- Verificación: sesión nueva `claude -p` (CLI 2.1.332) la listó y la invocó al pedir «prueba creator-skill».
- Comprobado: Codex ya usa `plugins-ia` desde Git; Claude Code también, pero con instalación local en este equipo. Falta añadirlo a la cuenta de Claude.
- Añadida `.agents/skills/creator-skill/` como prueba local de detección, sin plugin.
- Creada `llm-wiki/` y enlazada desde las instrucciones del proyecto.
- Verificación: `quick_validate.py` aprobó la skill; `git diff --check` sin errores.
- Detección automática en un chat nuevo: pendiente de prueba.
