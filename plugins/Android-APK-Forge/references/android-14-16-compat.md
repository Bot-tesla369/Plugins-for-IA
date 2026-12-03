# Compatibilidad Android 14–16 (API 34–36) y HyperOS / MIUI

Referencia operativa para auditar manifiestos, permisos y comportamiento en tiempo de ejecución en aplicaciones Android nativas.

## 1. Cambios clave por nivel de API

| API | Cambio crítico | Comprobación requerida |
| --- | --- | --- |
| **API 33 (Android 13)** | Permiso de runtime `POST_NOTIFICATIONS`. | Declarar en manifest y solicitarlo sin bloquear funciones esenciales si el usuario lo deniega. |
| **API 34 (Android 14)** | Tipos obligatorios en Foreground Services (`FOREGROUND_SERVICE_PHONE_CALL`, `dataSync`, etc.); `USE_FULL_SCREEN_INTENT` restringido en apps que no son llamadas/alarmas; `CallEndpoint` reemplaza `CallAudioState`. | Declarar `android:foregroundServiceType` en el `<service>` y su permiso específico; usar `ServiceCompat.startForeground` con el tipo exacto; mantener fallback `CallAudioState` para API 26–33. |
| **API 35 (Android 15)** | Edge-to-edge obligatorio por defecto; restricciones adicionales en lanzamiento de actividades en segundo plano (BAL); soporte de páginas de memoria de 16 KiB para bibliotecas nativas `.so`. | Aplicar `enableEdgeToEdge()`, `statusBarsPadding()` / `navigationBarsPadding()` / `imePadding()`; revisar `ActivityOptions` en `PendingIntent`; comprobar alineación si hay `.so`. |
| **API 36 (Android 16)** | Restricciones a `android:screenOrientation` fija en pantallas grandes/plegables; validación estricta de `NotificationCompat.CallStyle` ligado a un FGS activo. | Evitar bloquear `screenOrientation="portrait"` salvo justificación explícita y soportar scroll vertical; nunca emitir `CallStyle.forOngoingCall` fuera de un Foreground Service activo. |

## 2. Particularidades de Xiaomi HyperOS / MIUI

- **Ventanas flotantes y segundo plano**: además de `SYSTEM_ALERT_WINDOW`, HyperOS suele exigir activar *Mostrar ventanas emergentes mientras se ejecuta en segundo plano* y *Inicio automático* desde `miui.intent.action.APP_PERM_EDITOR` (con fallback seguro a `Settings.ACTION_APPLICATION_DETAILS_SETTINGS`).
- **Visibilidad de paquetes (`<queries>`)**: declarar explícitamente los `<intent>` que la app consulta vía `PackageManager.resolveActivity` o `queryIntentActivities` (por ejemplo accesos a ajustes MIUI, marcador, contactos o selector de fondos).
- **Optimización de batería**: ofrecer acceso directo opcional a exención de batería solo cuando un servicio en segundo plano lo justifique, nunca forzar permisos innecesarios.

## 3. Lista rápida de R8 / ProGuard

- Verificar que `isMinifyEnabled = true` y `isShrinkResources = true` no eliminen:
  - Componentes declarados en `AndroidManifest.xml` (`Activity`, `Service`, `InCallService`, `BroadcastReceiver`, `ContentProvider`, `TileService`).
  - Clases accedidas por reflexión, serialización JSON/Parcelable o vistas/overlays inflados dinámicamente.
  - Métodos `@JavascriptInterface` o callbacks nativos si existen.
