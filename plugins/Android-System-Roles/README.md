# Android System Roles

Plugin especializado en aplicaciones Android que asumen roles y servicios del sistema (`ROLE_DIALER`, `ROLE_SMS`, `InCallService`, notificaciones `CallStyle` en Foreground Service, overlays `TYPE_APPLICATION_OVERLAY` y proveedores locales).

## 1. Objective

Evitar errores silenciosos de plataforma en Android 8–16 (API 26–36) al implementar marcadores predeterminados, clientes SMS Dual-SIM, ventanas flotantes sobre otras apps y acceso seguro a `ContentResolver`.

## 2. Features

- **`telecom-dialer`**: flujo completo `TelecomManager.placeCall` → `InCallService` → `CallManager` → `InCallActivity`, `CallEndpoint` (API 34+) con fallback `CallAudioState`, Dual-SIM (`STATE_SELECT_PHONE_ACCOUNT`), DTMF y conferencia.
- **`overlay-floating-ui`**: tarjetas entrantes y píldoras arrastrables con `WindowManager` (`TYPE_APPLICATION_OVERLAY`), control de `Settings.canDrawOverlays` y sincronización con `InCallActivity`.
- **`system-notifications`**: canales separados de timbre/en curso, `ServiceCompat.startForeground` con `FOREGROUND_SERVICE_TYPE_PHONE_CALL`, `FullScreenIntent` y fallback seguro sin `CallStyle`.
- **`telephony-sms-check`**: revisión de `ROLE_SMS`, Dual-SIM, SMS multipartes, detección de OTP, callbacks de entrega y consultas defensivas a `ContactsContract`, `CallLog` y `Telephony.Sms`.

## 3. Requirements

- Proyecto Android nativo (Kotlin) con `minSdk >= 26`.
- Referencias internas incluidas en `references/telecom-and-fgs-rules.md`.

## 4. Installation and usage

Instala el plugin desde el marketplace `plugins-ia` en Codex o desde la carpeta local del repositorio.

Ejemplos de peticiones:
- *"Haz que salte la pantalla de llamada al marcar y soporte Dual-SIM en InCallService."*
- *"Añade una ventana flotante arrastrable para contestar llamadas sobre otras apps."*
- *"Comprueba si fallan los SMS largos multipartes con dos SIM en Android 15–16."*

## 5. Architecture

```txt
┌──────────────────────────────────────────────────────────┐
│ Android System Roles (android-system-roles)              │
├──────────────────────────────────────────────────────────┤
│ plugin.json / .codex-plugin/  Identidad y manifiestos    │
│ skills/telecom-dialer/        ROLE_DIALER e InCallService│
│ skills/overlay-floating-ui/   Ventanas flotantes overlay │
│ skills/system-notifications/  FGS CallStyle y canales    │
│ skills/telephony-sms-check/   ROLE_SMS, Dual-SIM, OTP    │
│ references/                   Reglas Telecom, FGS y API  │
└──────────────────────────────────────────────────────────┘
```

## 6. Limitations

- Los escenarios que dependen del operador móvil (Dual-SIM real, informes de entrega de red, llamadas VoLTE) requieren verificación en teléfono físico autorizado; las skills distinguen pruebas unitarias/emulador de pruebas de operador.

## 7. File index

```txt
Android-System-Roles/
├── README.md
├── plugin.json
├── .codex-plugin/
│   └── plugin.json
├── references/
│   └── telecom-and-fgs-rules.md
└── skills/
    ├── overlay-floating-ui/SKILL.md
    ├── system-notifications/SKILL.md
    ├── telecom-dialer/SKILL.md
    └── telephony-sms-check/SKILL.md
```
