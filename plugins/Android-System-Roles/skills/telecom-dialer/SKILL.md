---
name: telecom-dialer
description: Implement and debug Android ROLE_DIALER apps using TelecomManager, InCallService, CallEndpoint/CallAudioState routing, Dual-SIM account selection, DTMF, hold/swap, and conference calls. Use when building or fixing native phone dialer flows.
---

# Objective

Implement reliable end-to-end call handling in a default Android dialer (`ROLE_DIALER`) across API 26–36, including immediate outgoing screen launch, Dual-SIM selection, audio endpoint switching, and clean call teardown.

## When to use

- Building or debugging `InCallService`, `CallManager`, or `InCallActivity`.
- Fixing Bluetooth/speaker/earpiece audio routing (`CallEndpoint` on API 34+ vs `CallAudioState` on API 26–33).
- Adding Dual-SIM handling (`Call.STATE_SELECT_PHONE_ACCOUNT`), DTMF tones, call hold/swap, or conference calls.
- Out of scope: simple apps that only fire an `ACTION_DIAL` `tel:` intent without implementing `InCallService`.

## Inputs

- Required: Android dialer source tree (`AndroidManifest.xml`, `InCallService`, `CallManager`, `InCallActivity`).
- Reference: read `../../references/telecom-and-fgs-rules.md`.

## Procedure

1. Read `../../references/telecom-and-fgs-rules.md`.
2. Verify `AndroidManifest.xml` declares `InCallService` with `android.permission.BIND_INCALL_SERVICE`, `android.telecom.InCallService` intent filter, and required `<meta-data>` (`IN_CALL_SERVICE_UI=true`, `IN_CALL_SERVICE_RINGING=false` unless custom ringing is explicitly owned).
3. Ensure immediate outgoing UX: open `InCallActivity` on place-call preview with a safety timeout if `onCallAdded` never arrives, and handle `onBringToForeground(showDialpad)`.
4. Handle `Call.STATE_SELECT_PHONE_ACCOUNT` by surfacing available `PhoneAccountHandle` options from `Call.Details.extras` (`EXTRA_SUGGESTED_PHONE_ACCOUNTS` / `TelecomManager.callCapablePhoneAccounts`) and calling `call.phoneAccountSelected(handle, false)`.
5. Route audio using `requestCallEndpointChange` on API 34+ and `setAudioRoute` on API 26–33, listening to `onCallEndpointChanged` / `onAvailableCallEndpointsChanged` and `onCallAudioStateChanged`.
6. Unregister `Call.Callback` in `onCallRemoved` and verify state reset when `STATE_DISCONNECTED` fires.

## Outputs

Report modified files, handled call states, API 26–33 vs API 34+ audio paths, and unit/build checks executed.

## Constraints

- Never call `CallStyle` notifications outside an active Foreground Service inside `InCallService`.
- Keep all `ContactsContract` / `PhoneLookup` contact resolution off the main thread.
