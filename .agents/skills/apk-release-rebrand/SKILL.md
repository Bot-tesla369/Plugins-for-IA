---
name: apk-release-rebrand
description: Standardize an Android project's visible name, version, and root APK artifact filename (e.g. APK <Name>.apk) atomically while preserving applicationId upgrade compatibility and removing obsolete APK artifacts.
---

# Objective

Rename an Android project's visible display name and delivered `.apk` filename cleanly without breaking in-place upgrades (`applicationId` preserved) or leaving stale `.apk` files behind.

## When to use

- Renaming an app's visible launcher label, `rootProject.name`, or root `.apk` deliverable filename.
- Bumping `versionCode` and `versionName` as part of a release rename.
- Out of scope: changing `applicationId` or Kotlin package `namespace` (only do that when a deliberate breaking package migration is requested).

## Inputs

- Required: Android project root, new visible app name, and target root APK filename (e.g., `APK <Name>.apk`).
- Optional: new `versionCode` and `versionName`.

## Procedure

1. Inspect `settings.gradle(.kts)`, `app/build.gradle(.kts)`, `app/src/main/res/values/strings.xml`, and any existing `.apk` / `.apk.idsig` files at the project root.
2. Update visible identifiers without touching `applicationId` or `namespace`:
   - `settings.gradle(.kts)`: update `rootProject.name`.
   - `strings.xml`: update `app_name` (and any header/notification title strings that reference the old visible name).
   - `app/build.gradle(.kts)`: bump `versionCode` / `versionName` if requested.
3. Run unit tests and compile the release APK (`<gradle> :app:testDebugUnitTest :app:assembleRelease`).
4. Verify the new release APK with `aapt2 dump badging` and `apksigner verify` to confirm the new `application-label`, intact `applicationId`, and valid signature.
5. Copy the verified APK to `<TARGET_APK_NAME>` via a temporary file in the same directory, and only after verification succeeds, remove the obsolete root `.apk` (and `.idsig` if stale).

## Outputs

Report modified files, verified `application-label`, preserved `applicationId`, new APK path/size, and removed obsolete artifacts.

## Constraints

- Never change `applicationId` silently during a rebrand.
- Never delete the previous `.apk` until the newly built `.apk` passes binary verification.
