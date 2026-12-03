# Tokens AMOLED y catálogo verificado de iconos Material

## 1. Paleta base AMOLED (Negro puro + Carmesí)

| Token | Hex | Uso recomendado |
| --- | --- | --- |
| `AmoledBlack` | `#000000` | Fondo principal (píxeles apagados en OLED) |
| `SurfaceLow` | `#0B0507` | Contenedores sutiles, barras inferiores |
| `SurfaceMedium` | `#14090D` | Tarjetas, ítems de lista, campos de búsqueda |
| `SurfaceHigh` | `#1F0E14` | Modales, chips seleccionados, estados activos |
| `CrimsonPrimary` | `#FF1744` | Acento principal, FAB, foco y llamadas a la acción |
| `CrimsonSoft` | `#FF5252` | Acentos secundarios y bordes destacados |
| `AnswerGreen` | `#00E676` | Acción positiva (contestar llamada, confirmación) |
| `TextPrimary` | `#FFFFFF` | Títulos y contenido principal |
| `TextSecondary` | `#B8A6AC` | Subtítulos, marcas de tiempo y metadatos |
| `BorderSubtle` | `#2E161E` | Divisores y contornos de tarjetas |

## 2. Nombres verificados en `Icons.Rounded` (`material-icons-extended`)

Errores frecuentes de compilación y su equivalente real verificado:

| Nombre incorrecto habitual | Equivalente válido en `Icons.Rounded` |
| --- | --- |
| `Icons.Rounded.AddCall` | `Icons.Rounded.AddIcCall` |
| `Icons.Rounded.Sim` | `Icons.Rounded.SimCard` |
| `Icons.Rounded.Speaker` (para altavoz de llamada) | `Icons.Rounded.VolumeUp` |
| `Icons.Rounded.Mute` | `Icons.Rounded.MicOff` |
| `Icons.Rounded.Hangup` | `Icons.Rounded.CallEnd` |
| `Icons.Rounded.Keypad` | `Icons.Rounded.Dialpad` |

## 3. Reglas de accesibilidad y safe zones

- Objetivo táctil mínimo interactivo: **48 dp × 48 dp**.
- Icono adaptativo: lienzo `108dp × 108dp`, zona segura visible centrada en `66dp × 66dp` (margen de `21dp` por lado para evitar recortes en máscaras circulares/squircle).
- Edge-to-edge: usar `enableEdgeToEdge(statusBarStyle = SystemBarStyle.dark(Color.TRANSPARENT), navigationBarStyle = SystemBarStyle.dark(Color.TRANSPARENT))` y aplicar `statusBarsPadding()`, `navigationBarsPadding()` e `imePadding()` en los contenedores adecuados.
