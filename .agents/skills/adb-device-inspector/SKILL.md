---
name: adb-device-inspector
description: Inspect connected Android devices or emulators over ADB in strict read-only mode (model, Android/SDK version, OEM/HyperOS props, active ROLE_DIALER/ROLE_SMS holders, package status, and filtered logcat). Use before compatibility work or runtime debugging without modifying the device.
---

# Objective

Gather accurate device, OS, OEM, role, permission, and crash-log diagnostics from a connected Android device or AVD via ADB **without installing, uninstalling, or mutating device state**.

## When to use

- Checking manufacturer, model, Android version, API level, or Xiaomi HyperOS/MIUI version before implementing compatibility fixes.
- Verifying which package currently holds `ROLE_DIALER`, `ROLE_SMS`, or `ROLE_HOME`, or whether a target package is installed.
- Capturing a bounded, filtered `logcat` slice for a specific package or crash tag.
- Out of scope: installing APKs, revoking/granting permissions, changing default roles, or sending real SMS/calls (require explicit user authorization).

## Inputs

- Optional: target `applicationId` (e.g., `com.example.app`), specific device serial if multiple devices are attached, or crash/log tag.

## Procedure

1. List available targets first:
   ```bash
   adb devices -l
   ```
   - If zero devices are authorized, stop and report the exact state (`offline`, `unauthorized`, or none).
   - If multiple devices are attached and no serial was specified, list them and ask which serial to target before continuing; pass `-s <SERIAL>` on every subsequent command.
2. Collect read-only system properties:
   ```bash
   adb -s <SERIAL> shell getprop ro.product.manufacturer
   adb -s <SERIAL> shell getprop ro.product.model
   adb -s <SERIAL> shell getprop ro.build.version.release
   adb -s <SERIAL> shell getprop ro.build.version.sdk
   adb -s <SERIAL> shell getprop ro.miui.ui.version.name
   ```
3. Inspect active roles (read-only) when relevant:
   ```bash
   adb -s <SERIAL> shell cmd role get-role-holders android.app.role.DIALER
   adb -s <SERIAL> shell cmd role get-role-holders android.app.role.SMS
   ```
4. If an `applicationId` was given, inspect installed version and granted permissions without modifying them:
   ```bash
   adb -s <SERIAL> shell dumpsys package <PACKAGE> | grep -E "versionName|versionCode|granted=true|granted=false"
   ```
5. For crash diagnostics, capture a bounded dump (`adb -s <SERIAL> logcat -d -t 200 *:E` or filtered by package/tag), redacting phone numbers, SMS bodies, OTPs, and personal identifiers.

## Outputs

Return a concise diagnostic summary: device model, Android version/API, OEM skin, relevant role holders, package install status, and relevant filtered errors.

## Constraints

- **Strictly read-only**: never run `adb install`, `adb uninstall`, `pm grant`, `pm revoke`, or `cmd role add-role-holder` unless the user explicitly authorizes a state-changing action.
- Never dump raw SMS content, contacts, OTP codes, or full unredacted `logcat` buffers into reports or repository files.
