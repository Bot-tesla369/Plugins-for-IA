---
name: android-compat-audit
description: Audit AndroidManifest.xml, runtime permissions, Foreground Services, R8/ProGuard rules, and OEM behavior for Android 14-16 (API 34-36) and Xiaomi HyperOS/MIUI. Use before upgrading targetSdk or shipping a system-level APK.
---

# Objective

Catch Android 14–16 (API 34–36), R8 minification, and Xiaomi HyperOS/MIUI runtime compatibility defects before release.

## When to use

- Auditing an app targeting API 34, 35, or 36.
- Enabling or troubleshooting R8 (`isMinifyEnabled = true`, `isShrinkResources = true`).
- Adding Foreground Services, overlays (`SYSTEM_ALERT_WINDOW`), full-screen intents, or `RoleManager` integrations.
- Out of scope: visual Compose layout review (use `compose-review`).

## Inputs

- Required: Android project root (`app/src/main/AndroidManifest.xml`, `app/build.gradle(.kts)`, `app/proguard-rules.pro` if present).
- Reference: read `../../references/android-14-16-compat.md` before auditing.

## Procedure

1. Read `../../references/android-14-16-compat.md` and inspect `app/build.gradle(.kts)` to confirm `minSdk`, `targetSdk`, `compileSdk`, and R8 flags.
2. Audit `AndroidManifest.xml`:
   - Every `<service>` using `startForeground` must declare `android:foregroundServiceType` and the matching permission (`FOREGROUND_SERVICE_*`).
   - Check `android:exported` on all components with `<intent-filter>`.
   - Check `<queries>` for any external intents queried via `PackageManager` (including MIUI/HyperOS settings intents).
   - Flag fixed `android:screenOrientation` attributes when `targetSdk >= 36`.
   - Flag `android.permission.INTERNET` if the app is designed to be offline-first.
3. Audit runtime code for API 34–36 pitfalls:
   - `NotificationCompat.CallStyle.forOngoingCall` only emitted while a Foreground Service is active.
   - `PendingIntent` background activity launch (BAL) flags and `ActivityOptions` where needed.
   - Safe fallback when opening OEM permission editors (`miui.intent.action.APP_PERM_EDITOR` -> `Settings.ACTION_APPLICATION_DETAILS_SETTINGS`).
4. Audit `proguard-rules.pro` when `isMinifyEnabled = true`:
   - Verify `-keep` rules protect manifest-declared components, reflection-loaded classes, custom overlays, and serialized models.

## Outputs

Return a prioritized findings table with:
- Severity (`High`, `Medium`, `Low`), file and line, affected API/OEM, concrete risk, and minimal code/manifest fix.

## Constraints

- Distinguish confirmed defects observed in project files from conditional OEM notes.
- Do not add unnecessary permissions to silence warnings.
