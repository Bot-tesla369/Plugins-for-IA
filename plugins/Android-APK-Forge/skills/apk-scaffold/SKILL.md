---
name: apk-scaffold
description: Scaffold a clean native Android project using Kotlin, Jetpack Compose Material 3, Gradle Kotlin DSL, and offline-first defaults without INTERNET permission. Use when creating a new Android APK project from scratch.
---

# Objective

Create a minimal, compilable Android Kotlin + Jetpack Compose project structure with Gradle Kotlin DSL, R8 release configuration, and privacy-first manifest defaults.

## When to use

- Starting a new native Android APK subproject from scratch.
- Standardizing Gradle files (`settings.gradle.kts`, `build.gradle.kts`, `gradle.properties`, `local.properties`) across sister apps.
- Out of scope: migrating an existing multi-module legacy Java app without explicit migration scope.

## Inputs

- Required: app display name, `applicationId` (e.g., `com.example.myapp`), target directory, and desired `minSdk` / `targetSdk` (default `minSdk = 26`, `targetSdk = 35` or `36` depending on installed SDK).
- Optional: whether `INTERNET` permission is explicitly required (default: **excluded**).

## Procedure

1. Inspect the local SDK first (`android_doctor.py` on a sibling project or check `$ANDROID_HOME`/`~/Android/Sdk/platforms`) so `compileSdk` matches an installed platform.
2. Create the standard Gradle Kotlin DSL layout:
   - `settings.gradle.kts` (`rootProject.name`, Google/MavenCentral repositories, `include(":app")`).
   - Root `build.gradle.kts` (AGP, Kotlin Android, Kotlin Compose plugins with `apply false`).
   - `gradle.properties` (`android.useAndroidX=true`, `android.nonTransitiveRClass=true`, sensible JVM heap).
   - `app/build.gradle.kts` (Compose enabled, `release` build type with `isMinifyEnabled = true` and `isShrinkResources = true`, `proguard-rules.pro`, JUnit 4 test dependency).
   - `app/src/main/AndroidManifest.xml` (no `INTERNET` permission unless explicitly requested; `android:exported="true"` on launcher activity).
   - `app/src/main/res/values/strings.xml` and `themes.xml`.
   - `app/src/main/java/<package>/MainActivity.kt` with `enableEdgeToEdge()`.
   - `app/src/test/java/<package>/` with at least one smoke unit test.
3. Verify the scaffold builds with `:app:testDebugUnitTest` and `:app:assembleDebug` (or `:app:assembleRelease`).

## Outputs

List created files, chosen SDK/AGP/Kotlin versions, and the exact verification command results.

## Constraints

- Never commit hardcoded personal paths in tracked files; keep `local.properties` local or documented as environment-specific.
- Do not add `android.permission.INTERNET` unless the user explicitly asks for network functionality.
