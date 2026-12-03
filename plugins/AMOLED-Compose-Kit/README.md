# AMOLED Compose Kit

Sistema de diseño y revisión visual para aplicaciones Android en **Jetpack Compose Material 3** con estética **AMOLED negro puro + acento carmesí**.

## 1. Objective

Mantener coherencia visual, legibilidad OLED, soporte edge-to-edge y accesibilidad en toda una colección de apps Android en Jetpack Compose, evitando errores de compilación con iconos y fallos de layout con teclado o fuentes grandes.

## 2. Features

- **`amoled-theme-tokens`**: tokens de color AMOLED (`#000000`, superficies oscuras, acento `#FF1744`, acciones positivas `#00E676`), contraste y configuración `enableEdgeToEdge`.
- **`compose-review`**: auditoría de layouts Compose (insets, teclado IME, escala de fuente, navegación gestual y de 3 botones, objetivos táctiles >= 48 dp, accesibilidad y estados vacío/cargando/error).
- **`adaptive-icon-generator`**: generación de iconos adaptativos vectoriales (`ic_launcher_background.xml`, `ic_launcher_foreground.xml`, `mipmap-anydpi-v26`).

## 3. Requirements

- Proyecto Android con Jetpack Compose Material 3.
- `material-icons-extended` si se utilizan iconos extendidos.

## 4. Installation and usage

Instala el plugin desde el marketplace `plugins-ia` en Codex o desde la carpeta local del repositorio.

Ejemplos de peticiones:
- *"Revisa este chat AMOLED en Compose con teclado abierto y letras grandes."*
- *"Aplica los tokens AMOLED negro/carmesí y edge-to-edge a esta pantalla."*
- *"Genera un icono adaptativo vectorial para esta app Android."*

## 5. Architecture

```txt
┌──────────────────────────────────────────────────────────┐
│ AMOLED Compose Kit (amoled-compose-kit)                  │
├──────────────────────────────────────────────────────────┤
│ plugin.json / .codex-plugin/  Identidad y manifiestos    │
│ skills/amoled-theme-tokens/   Paleta AMOLED y Theme.kt   │
│ skills/compose-review/        Revisión UI y accesibilidad│
│ skills/adaptive-icon-generator/ Iconos adaptativos XML   │
│ references/                   Tokens y catálogo de iconos│
└──────────────────────────────────────────────────────────┘
```

## 6. Limitations

- No sustituye capturas o pruebas visuales en un dispositivo real; las revisiones estáticas distinguen siempre lo verificado en código de lo comprobado visualmente en pantalla o preview.

## 7. File index

```txt
AMOLED-Compose-Kit/
├── README.md
├── plugin.json
├── .codex-plugin/
│   └── plugin.json
├── references/
│   └── amoled-tokens-and-icons.md
└── skills/
    ├── adaptive-icon-generator/SKILL.md
    ├── amoled-theme-tokens/SKILL.md
    └── compose-review/SKILL.md
```
