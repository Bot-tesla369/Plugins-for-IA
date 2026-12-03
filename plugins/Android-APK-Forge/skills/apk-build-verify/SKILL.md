---
name: apk-build-verify
description: Build Android APKs (debug or release with R8), run unit tests and lint, and verify the resulting APK with aapt2, apksigner, zipalign, and SHA-256. Use when compiling, verifying, or replacing a release APK.
---

# Objective

Produce a verified Android APK with separate status reporting for unit tests, lint, assembly, and binary inspection (`aapt2`, `apksigner`, `zipalign`, SHA-256, and optional comparison against a previous APK).

## When to use

- Compiling a debug or release APK (including R8 minification and resource shrinking).
- Verifying permissions (such as confirming absence of `INTERNET` in offline-first apps), certificate continuity, alignment, and metadata of an existing APK.
- Out of scope: inspecting a live phone over ADB (use `adb-device-inspector`) or writing UI code.

## Inputs

- Required: Android project root or APK file path.
- Optional: module (default `:app`), build variant (default `release`), previous APK path for comparison, and destination filename if replacing a published APK.

## Procedure

1. If building from source, resolve the Gradle binary first (using `android_doctor.py` if `./gradlew` is absent). Confirm module and variant when a project has multiple modules or product flavors.
2. Execute checks and preserve each status independently:
   - Unit tests: `<gradle> :app:testDebugUnitTest`
   - Optional lint when requested or configured: `<gradle> :app:lintDebug`
   - Assembly: `<gradle> :app:assembleRelease` (or requested variant)
3. Locate the output APK via `app/build/outputs/apk/<variant>/output-metadata.json` and confirm whether it is universal or ABI-split.
4. Run the binary inspector:
   ```bash
   python3 ../../scripts/apk_inspect.py --apk "<APK_PATH>" [--compare "<PREV_APK>"] --json
   ```
5. Review the JSON checks:
   - `zip-structure` passed; note `native_abis` (if `.so` files are present, verify 16 KiB page-size alignment requirements for Android 15+).
   - `aapt2-badging`: verify `applicationId`, `label`, `versionCode`, `versionName`, `minSdk`, `targetSdk`, and `has_internet_permission`.
   - `apksigner-verify`: confirm valid v2/v3 signature and note if signed with a debug key or if `same_certificate` changed compared to the previous APK.
   - `zipalign-check`: confirm 4-byte alignment.
6. Only if replacement was explicitly requested and inspection passed, copy to the target destination via a temporary file in the same directory so the previous deliverable is never corrupted on failure.

## Outputs

Provide a structured summary with:
- Individual pass/fail status for unit tests, lint, and Gradle assembly.
- APK path, exact size in bytes/MB, SHA-256, `applicationId`, `versionName` (`versionCode`), `minSdk`/`targetSdk`, permission count, `INTERNET` status, signature status, and comparison delta if applicable.

## Constraints

- Never overwrite a previous release APK before the new APK passes `apk_inspect.py`.
- Report missing tools (`aapt2`, `apksigner`, `zipalign`) as `unavailable`, never as passed.
