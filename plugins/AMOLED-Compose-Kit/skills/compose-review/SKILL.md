---
name: compose-review
description: Audit Jetpack Compose screens for insets, IME keyboard behavior, large font scaling, gesture and 3-button navigation, 48 dp touch targets, contrast, accessibility, and empty/loading/error states. Use when reviewing or hardening Android Compose UI.
---

# Objective

Identify layout, inset, accessibility, and state-handling defects in Jetpack Compose screens before shipping an APK.

## When to use

- Reviewing Compose screens (chat lists, dialers, contact sheets, forms, settings) for visual or usability issues.
- Checking behavior with the soft keyboard open, large font scale (`1.3x`–`2.0x`), landscape/small screens, or gesture vs 3-button navigation.
- Out of scope: web CSS/HTML reviews or backend repository logic.

## Inputs

- Required: target Compose `.kt` files (screens, components, `MainActivity.kt`).
- Reference: read `../../references/amoled-tokens-and-icons.md`.

## Procedure

1. Read `../../references/amoled-tokens-and-icons.md`.
2. Inspect each target screen across these axes:
   - **Insets & IME**: `statusBarsPadding()`, `navigationBarsPadding()`, `imePadding()`, and `Scaffold` `innerPadding` applied without double-padding or clipped bottom bars.
   - **Keyboard & focus**: input fields stay visible above the IME; submit/dismiss actions work cleanly.
   - **Font scaling & overflow**: `maxLines` + `TextOverflow.Ellipsis` on single-line labels, `LazyRow` or `FlowRow` for chip groups, and vertical scrolling on compact/landscape screens.
   - **Accessibility & touch targets**: interactive controls >= `48.dp` minimum touch target, non-null `contentDescription` on icon buttons, legible OLED contrast.
   - **UI states**: explicit handling of empty, loading, permission-denied, and error states.
   - **Material Icons**: verify `Icons.Rounded.*` names against known compilation pitfalls.
3. For every finding, record the exact file/line, trigger condition (e.g., IME open + 3-button nav, font scale 1.5x), user-visible effect, and recommended fix or test case.

## Outputs

Provide a findings table ordered by impact, plus a verification checklist distinguishing static code review from rendered preview/device verification.

## Constraints

- Do not claim visual rendering was verified unless a Compose preview or device screenshot was actually inspected.
- Prioritize app-owned components over third-party library internals.
