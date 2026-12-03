---
name: overlay-floating-ui
description: Implement draggable floating Android overlays (TYPE_APPLICATION_OVERLAY) for incoming call cards and minimized call pills synchronized with InCallActivity lifecycle. Use when adding or debugging floating windows over other apps.
---

# Objective

Build a leak-free `WindowManager` overlay (`TYPE_APPLICATION_OVERLAY`) that displays incoming actions or a minimized draggable pill while the user is in another app, and hides cleanly when the full activity is visible.

## When to use

- Adding or fixing floating incoming-call cards or minimized call pills over other apps.
- Synchronizing overlay visibility with `InCallActivity` `onStart`/`onStop` and `Settings.canDrawOverlays`.
- Out of scope: in-app dialogs or bottom sheets that do not draw over other apps.

## Inputs

- Required: overlay controller/service class, `AndroidManifest.xml`, and host activity lifecycle hooks.

## Procedure

1. Verify `SYSTEM_ALERT_WINDOW` is declared in `AndroidManifest.xml` and always guard `WindowManager.addView` with `Settings.canDrawOverlays(context)`.
2. Configure `WindowManager.LayoutParams` with `TYPE_APPLICATION_OVERLAY`, `FLAG_NOT_FOCUSABLE`, `FLAG_LAYOUT_IN_SCREEN`, and `PixelFormat.TRANSLUCENT`.
3. Implement drag handling with touch-slop distinction between tap (re-open full screen) and drag (update `x`/`y` clamped to screen bounds via `updateViewLayout`).
4. Synchronize lifecycle: hide the floating pill when `InCallActivity` is in the foreground (`onStart`) and show it only while an active/ringing call exists and the activity moves to background (`onStop`), then remove all views unconditionally on `STATE_DISCONNECTED` or service destroy.
5. Guard `addView`, `updateViewLayout`, and `removeViewImmediate` against `WindowManager.BadTokenException` and `IllegalArgumentException` (view already removed).

## Outputs

Report overlay states, permission fallback flow (including HyperOS/MIUI background popup guidance when applicable), and lifecycle cleanup checks.

## Constraints

- Never crash if overlay permission is revoked at runtime; degrade cleanly to notification-based controls.
- Always release `WindowManager` views on call disconnect to prevent window leaks.
