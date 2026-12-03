# Reglas de Telecom, Foreground Services y Telefonía (API 26–36)

## 1. Máquina de estados de `InCallService`

```txt
[TelecomManager.placeCall / Llamada entrante]
      │
      ▼
[InCallService.onCallAdded]
      ├── STATE_SELECT_PHONE_ACCOUNT ──► Mostrar selector Dual-SIM (PhoneAccountHandle)
      ├── STATE_RINGING              ──► FGS + FullScreenIntent / Tarjeta overlay entrante
      ├── STATE_DIALING / CONNECTING ──► Mostrar InCallActivity inmediata + FGS en curso
      ├── STATE_ACTIVE / HOLDING     ──► Controles audio (CallEndpoint / CallAudioState), DTMF, Hold
      └── STATE_DISCONNECTED         ──► Limpiar overlay, detener FGS, cerrar InCallActivity
```

## 2. Reglas críticas de `NotificationCompat.CallStyle` (API 34–36)

1. **Nunca** emitir `CallStyle.forOngoingCall` fuera de un Foreground Service activo: Android 14–16 lanza `IllegalArgumentException` o bloquea la notificación y puede impedir la transición a `InCallActivity`.
2. Declarar `android:foregroundServiceType="phoneCall"` en `<service>` y `FOREGROUND_SERVICE_PHONE_CALL` + `MANAGE_OWN_CALLS` (si aplica) en `AndroidManifest.xml`.
3. Separar canales de notificación:
   - Canal entrante (`IMPORTANCE_HIGH` con sonido/vibración y `FullScreenIntent`).
   - Canal en curso (`IMPORTANCE_LOW` silencioso para la llamada activa).
4. Envolver `startForeground` con `try/catch` defensivo y ofrecer una notificación estándar de respaldo si el sistema rechaza `CallStyle`.

## 3. Matriz de telefonía y SMS por nivel de API

| API | Punto de control |
| --- | --- |
| **API 26** | Canales de notificación obligatorios; `CallAudioState` para ruteo de audio. |
| **API 29** | `RoleManager` (`ROLE_DIALER`, `ROLE_SMS`) reemplaza `TelecomManager.ACTION_CHANGE_DEFAULT_DIALER`. |
| **API 31** | `PendingIntent` requiere `FLAG_IMMUTABLE` o `FLAG_MUTABLE`; `BLUETOOTH_CONNECT` en runtime para audio BT. |
| **API 33** | `POST_NOTIFICATIONS` en runtime; `RECEIVER_EXPORTED` / `RECEIVER_NOT_EXPORTED` en receivers dinámicos. |
| **API 34** | `CallEndpoint` reemplaza `CallAudioState`; tipos FGS obligatorios; `USE_FULL_SCREEN_INTENT` restringido. |
| **API 35–36** | Restricciones BAL en lanzamientos desde segundo plano; validación estricta de `CallStyle` y orientación. |
