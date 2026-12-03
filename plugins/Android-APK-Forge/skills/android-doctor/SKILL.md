---
name: android-doctor
description: Diagnose Android Gradle, JDK, AGP, SDK, and build-tools availability and identify the root cause of build failures before changing versions. Use when Gradle fails, SDK components are missing, or opening an unfamiliar Android project.
---

# Objective

Detect the effective Android build toolchain (`gradle`/`gradlew`, `java`, `sdk.dir`, `platforms`, `aapt2`, `apksigner`, `zipalign`, `adb`) and isolate the first failing build cause without printing environment secrets or making unnecessary version bumps.

## When to use

- Gradle fails to sync, configure, or compile.
- A project lacks a Gradle wrapper (`gradlew`) and needs the local `gradle` binary resolved.
- `compileSdk`, `minSdk`, `targetSdk`, JDK, or AGP compatibility must be verified before building.
- Out of scope: non-Android repositories or editing application business logic.

## Inputs

- Required: Android project root directory (containing `settings.gradle.kts` or `settings.gradle`).
- Optional: exact Gradle error log or failing task name.

## Procedure

1. Run the deterministic inspector script from the plugin directory:
   ```bash
   python3 ../../scripts/android_doctor.py --project "<PROJECT_ROOT>" --json
   ```
2. Verify exit code (`0` = valid, `1` = missing critical component or check failed, `2` = invalid path) and inspect the JSON output.
3. Resolve Gradle in priority order: `./gradlew` first, then `gradle` in `PATH`, then local user installations (`~/.local/share/gradle/gradle-*/bin/gradle`).
4. Compare `compileSdk` from `app/build.gradle(.kts)` against `installed_platforms`. Separate the JDK running Gradle from the bytecode target (`jvmTarget` / `sourceCompatibility`).
5. When diagnosing a build failure, capture the **first** failing task and its root message. Classify it as: missing SDK/platform, missing dependency/offline cache, incompatible JDK/AGP, or code/resource error. Do not recommend upgrading AGP or Kotlin to work around a cache or missing-SDK error.

## Outputs

Report:
- Resolved paths for Gradle (and source: wrapper / path / local-share), Java, Android SDK, and build-tools.
- Parsed `applicationId`, `compileSdk`, `minSdk`, and `targetSdk`.
- Exact failing check or Gradle task and the smallest actionable fix.

## Constraints

- Never print full environment variables, `local.properties` credentials, or keystore passwords.
- Do not modify `build.gradle(.kts)` versions unless the incompatibility is proven by tool output.
