---
name: telephony-sms-check
description: Audit and implement Android ROLE_SMS, Dual-SIM routing, multipart SMS, OTP detection, delivery callbacks, and local ContentResolver queries (ContactsContract, CallLog, Telephony.Sms) across API 26-36. Use when working on SMS or local telephony providers.
---

# Objective

Verify and harden SMS role registration, Dual-SIM sending/receiving, multipart assembly, OTP parsing, and local `ContentResolver` queries across Android 8–16 (API 26–36).

## When to use

- Implementing or auditing `ROLE_SMS` (`SMS_DELIVER`, `WAP_PUSH_DELIVER`, `RESPOND_VIA_MESSAGE`, `SENDTO` `sms:`/`smsto:`).
- Checking Dual-SIM `SubscriptionManager` selection, multipart SMS (`divideMessage` / `sendMultipartTextMessage`), delivery/sent `PendingIntent` callbacks, or OTP extraction.
- Hardening `ContactsContract`, `CallLog.Calls`, or `Telephony.Sms` queries and `ContentObserver` debouncing.
- Out of scope: apps that only launch an external `sms:` or `tel:` chooser intent.

## Inputs

- Required: Android project root (`AndroidManifest.xml`, SMS receivers/services, repositories, and unit tests).
- Reference: read `../../references/telecom-and-fgs-rules.md`.

## Procedure

1. Read `../../references/telecom-and-fgs-rules.md`.
2. Trace the full pipeline in order:
   `AndroidManifest.xml` -> `RoleManager.ROLE_SMS` -> runtime permissions -> `SubscriptionManager` (SIM) -> `ContentResolver` persistence -> sent/delivered `BroadcastReceiver` callbacks -> notification/UI update.
3. Verify Dual-SIM & multipart edge cases:
   - Explicit `subscriptionId` resolution via `SmsManager.createForSubscriptionId` (API 31+) with fallback for API 26–30.
   - Multipart messages: distinct request codes per part, handling out-of-order, duplicate, or partial failure callbacks.
   - Broadcast receiver registration uses `RECEIVER_NOT_EXPORTED` / `RECEIVER_EXPORTED` on API 33+.
4. Audit `ContentResolver` queries (`ContactsContract`, `CallLog.Calls`, `Telephony.Sms`):
   - Always close cursors (`use {}`), run off the main thread (`Dispatchers.IO`), guard missing permissions (`SecurityException`), and debounce `ContentObserver` reloads.
5. Build a compatibility matrix covering API 26, 29, 31, 33, 35, and 36 for the changed flow, explicitly flagging scenarios that require a physical SIM/carrier (real delivery reports, dual-SIM carrier quirks) vs what unit tests or an emulator cover.

## Outputs

Deliver:
- API 26–36 compatibility matrix (`API × permission/role state × SIM`).
- List of verified unit tests / fixtures and remaining carrier-only manual checks.

## Constraints

- Never dump real user SMS messages, OTP codes, or contact records into logs or reports; use synthetic fixtures.
- Separate code-verified checks from carrier-dependent runtime behavior.
