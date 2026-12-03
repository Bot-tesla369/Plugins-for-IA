# Android APK Forge

Plugin para diagnosticar entornos Android, crear proyectos Kotlin + Jetpack Compose, auditar compatibilidad con Android 14–16 y HyperOS, compilar APKs release con R8 y verificar binarios firmados.

## 1. Objective

Estandarizar el ciclo técnico de construcción y verificación de aplicaciones Android nativas sin depender de rutas locales fijas ni inspecciones manuales repetitivas.

## 2. Features

- **Diagnóstico determinista de toolchain (`android-doctor`)**: detecta Gradle wrapper o instalación local, Java, Android SDK, `build-tools` (`aapt2`, `apksigner`, `zipalign`), `adb` y niveles `compileSdk` / `minSdk` / `targetSdk`.
- **Compilación y verificación binaria (`apk-build-verify`)**: ejecuta tests unitarios, lint y compilación release, valida `output-metadata.json`, comprueba firma, alineación, permisos, SHA-256 y comparación entre APKs.
- **Auditoría Android 14–16 y OEM (`android-compat-audit`)**: revisa `AndroidManifest.xml`, Foreground Services, `USE_FULL_SCREEN_INTENT`, `SYSTEM_ALERT_WINDOW`, `<queries>`, restricciones de API 36, reglas R8/ProGuard y ajustes de HyperOS/MIUI.
- **Scaffolding base (`apk-scaffold`)**: genera la estructura mínima de proyecto Android Kotlin + Compose sin permiso `INTERNET` salvo petición explícita.

## 3. Requirements

- Python 3.9+ (solo biblioteca estándar para `scripts/`).
- JDK y Android SDK con `build-tools` instalados para ejecutar compilación e inspección binaria (`aapt2`, `apksigner`, `zipalign`).
- Gradle Wrapper (`./gradlew`) o instalación local de `gradle`.

## 4. Installation and usage

Instala el plugin desde el marketplace `plugins-ia` en Codex o desde la carpeta local del repositorio.

Ejemplos de peticiones:
- *"Diagnostica por qué falla Gradle en este proyecto Android."*
- *"Compila el APK release y verifica permisos, alineación y firma."*
- *"Audita la compatibilidad de este manifest con Android 16 y HyperOS."*

Uso directo de los scripts CLI:

```bash
python3 scripts/android_doctor.py --project /ruta/al/proyecto --json
python3 scripts/apk_inspect.py --apk /ruta/app-release.apk --json
```

## 5. Architecture

```txt
┌──────────────────────────────────────────────────────────┐
│ Android APK Forge (android-apk-forge)                    │
├──────────────────────────────────────────────────────────┤
│ plugin.json / .codex-plugin/  Identidad y manifiestos    │
│ skills/android-doctor/        Diagnóstico de entorno     │
│ skills/apk-build-verify/      Build, R8 e inspección APK │
│ skills/android-compat-audit/  Auditoría API 34–36/OEM    │
│ skills/apk-scaffold/          Estructura base de app     │
│ scripts/android_doctor.py     Detección determinista CLI │
│ scripts/apk_inspect.py        Verificación binaria CLI   │
│ references/                   Cambios API 34–36 y OEM    │
│ tests/                        Pruebas unitarias Python   │
└──────────────────────────────────────────────────────────┘
```

## 6. Limitations

- No instala SDKs, licencias ni componentes de Android automáticamente sin confirmación del usuario.
- No realiza pruebas instrumentadas ni despliega en dispositivos físicos (usa la skill `adb-device-inspector` para inspección ADB en solo lectura).

## 7. File index

```txt
Android-APK-Forge/
├── README.md
├── plugin.json
├── .codex-plugin/
│   └── plugin.json
├── references/
│   └── android-14-16-compat.md
├── scripts/
│   ├── android_doctor.py
│   └── apk_inspect.py
├── skills/
│   ├── android-compat-audit/SKILL.md
│   ├── android-doctor/SKILL.md
│   ├── apk-build-verify/SKILL.md
│   └── apk-scaffold/SKILL.md
└── tests/
    └── test_cli.py
```
