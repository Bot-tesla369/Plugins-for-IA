# Decisiones

## 2026-12-03

- Se consolida la suite de desarrollo Android APK en tres plugins con manifiesto dual (`plugin.json` y `.codex-plugin/plugin.json`) —`Android-APK-Forge`, `Android-System-Roles` y `AMOLED-Compose-Kit`— y cuatro skills sueltas en `.agents/skills/` (`adb-device-inspector`, `android-unit-test-runner`, `apk-release-rebrand`, `llm-wiki-sync`).
- Los scripts CLI de `Android-APK-Forge` (`android_doctor.py` y `apk_inspect.py`) usan únicamente la biblioteca estándar de Python, salida `--json` determinista y descubrimiento portable sin rutas personales embebidas.

## 2026-12-01

- Las skills sueltas viven en `.agents/skills/`. El catálogo se genera a partir de `plugins/`, así que solo cambia cuando cambia la distribución de plugins.
- Este repositorio ya usa `AGENTS.md` como fuente de instrucciones. `CLAUDE.md` la importa para mantener una sola versión del texto.
