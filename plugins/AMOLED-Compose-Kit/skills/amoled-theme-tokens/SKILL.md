---
name: amoled-theme-tokens
description: Define or align Jetpack Compose Material 3 AMOLED black and crimson theme tokens, OLED-safe surfaces, edge-to-edge system bars, and XML themes. Use when creating or unifying AMOLED UI styling in Android apps.
---

# Objective

Establish a consistent, legible pure-black AMOLED theme (`#000000` background + crimson accents) in `Theme.kt` and `themes.xml` with proper edge-to-edge system bar handling.

## When to use

- Setting up or standardizing `Theme.kt`, `Color.kt`, and `res/values/themes.xml` across AMOLED Android apps.
- Fixing white flashes on launch or mismatched status/navigation bar colors in edge-to-edge mode.
- Out of scope: CSS web theming or non-Compose XML-only apps without Compose UI.

## Inputs

- Required: Android project `ui/theme/` directory and `res/values/themes.xml` (and `MainActivity.kt` for `enableEdgeToEdge`).
- Reference: read `../../references/amoled-tokens-and-icons.md`.

## Procedure

1. Read `../../references/amoled-tokens-and-icons.md`.
2. Define or align `darkColorScheme` with `#000000` `background`, `#0B0507`/`#14090D`/`#1F0E14` surface tiers, `#FF1744` primary accent, `#FFFFFF` primary text, and `#B8A6AC` secondary text (preserving user-configurable accent overrides if the app supports them).
3. Set `android:windowBackground` to `#000000` in `res/values/themes.xml` to eliminate startup flashes on OLED screens.
4. Configure `enableEdgeToEdge()` in `MainActivity.onCreate` with transparent dark system bar styles so icons stay high-contrast against pure black.
5. Verify contrast on interactive surfaces and confirm compilation with Gradle.

## Outputs

List updated theme files, applied color tokens, edge-to-edge setup, and build check result.

## Constraints

- Keep true `#000000` on main backgrounds; do not replace it with gray Material defaults unless requested.
- Avoid referencing unverified `Icons.Rounded.*` names; check `../../references/amoled-tokens-and-icons.md`.
