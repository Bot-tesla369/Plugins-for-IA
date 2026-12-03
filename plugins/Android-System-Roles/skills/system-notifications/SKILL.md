---
name: system-notifications
description: Configure Android Foreground Service notifications, CallStyle (API 34-36), separate ringing/ongoing channels, FullScreenIntent, and safe fallbacks. Use when notifications fail to show, crash on Android 14-16, or block full-screen call transitions.
---

# Objective

Ensure Foreground Service and `CallStyle` notifications comply with Android 13–16 runtime rules without crashing `InCallService` or dropping incoming alerts.

## When to use

- Fixing `IllegalArgumentException` or silent failures on `NotificationCompat.CallStyle`.
- Separating ringing (`IMPORTANCE_HIGH`) and ongoing (`IMPORTANCE_LOW`) notification channels.
- Configuring `ServiceCompat.startForeground` with `FOREGROUND_SERVICE_TYPE_PHONE_CALL` and `FullScreenIntent`.
- Out of scope: basic marketing/push notifications or Firebase Cloud Messaging setup.

## Inputs

- Required: notification helper/manager class, Foreground Service class, and `AndroidManifest.xml`.
- Reference: read `../../references/telecom-and-fgs-rules.md`.

## Procedure

1. Read `../../references/telecom-and-fgs-rules.md`.
2. Verify manifest permissions (`POST_NOTIFICATIONS`, `FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_PHONE_CALL`, `USE_FULL_SCREEN_INTENT`) and `android:foregroundServiceType="phoneCall"` on the `<service>`.
3. Verify separate notification channels exist with stable IDs:
   - Ringing channel: `IMPORTANCE_HIGH`, lockscreen visibility public, `FullScreenIntent` attached.
   - Ongoing channel: `IMPORTANCE_LOW`, silent, `setOngoing(true)`.
4. Ensure `CallStyle.forIncomingCall` / `CallStyle.forOngoingCall` is only posted via `ServiceCompat.startForeground(...)` on an active Foreground Service, passing `ServiceInfo.FOREGROUND_SERVICE_TYPE_PHONE_CALL` on API 29+.
5. Add a defensive `try/catch` fallback to a standard `NotificationCompat.Builder` (without `CallStyle`) if the OS rejects `CallStyle`, so the call UI still launches.
6. Ensure all `PendingIntent` instances specify `FLAG_IMMUTABLE` (or `FLAG_MUTABLE` only where inline reply/remote input requires it).

## Outputs

Summarize channel IDs, FGS type declarations, fallback behavior, and verified API guards.

## Constraints

- Never emit `CallStyle.forOngoingCall` via `NotificationManager.notify` outside an active FGS.
- Do not silently swallow exceptions without logging or falling back to a safe notification.
