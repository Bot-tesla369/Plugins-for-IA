---
name: adaptive-icon-generator
description: Create Android vector adaptive launcher icons (ic_launcher_background.xml, ic_launcher_foreground.xml, mipmap-anydpi-v26) respecting the 108dp canvas and 66dp safe zone. Use when generating or updating an Android app launcher icon.
---

# Objective

Generate crisp, scalable XML adaptive launcher icons (`mipmap-anydpi-v26`) with AMOLED-friendly contrast and proper safe-zone margins so no launcher mask clips the emblem.

## When to use

- Creating a new launcher icon or replacing a default Android placeholder icon.
- Adding monochrome themed icon support (`<monochrome>`) for Android 13+.
- Out of scope: raster photo editing or marketing store banners.

## Inputs

- Required: Android `app/src/main/res/` directory, desired motif/emblem, and palette (default AMOLED `#000000` background + `#FF1744` crimson emblem).

## Procedure

1. Read `../../references/amoled-tokens-and-icons.md` for palette tokens and the `108dp` canvas / `66dp` safe zone rule.
2. Create or update:
   - `res/drawable/ic_launcher_background.xml` (`108dp × 108dp` vector with pure black or subtle AMOLED gradient).
   - `res/drawable/ic_launcher_foreground.xml` (`108dp × 108dp` vector keeping all essential strokes inside coordinates `21..87` on both X and Y axes).
   - `res/mipmap-anydpi-v26/ic_launcher.xml` and `ic_launcher_round.xml` referencing `@drawable/ic_launcher_background`, `@drawable/ic_launcher_foreground`, and optional `<monochrome>`.
3. Verify `AndroidManifest.xml` points `android:icon` and `android:roundIcon` to `@mipmap/ic_launcher` / `@mipmap/ic_launcher_round`.
4. Compile resources with Gradle (`:app:assembleDebug` or `:app:assembleRelease`) to ensure valid Android VectorDrawable XML syntax.

## Outputs

List created/updated XML resource files, safe-zone coordinate bounds used, and Gradle resource compilation status.

## Constraints

- Never use unsupported SVG features in Android VectorDrawable XML (avoid CSS styles, `<filter>`, or external `<image>` links).
- Keep the foreground graphic strictly within the `66dp × 66dp` safe zone.
