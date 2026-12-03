---
name: android-unit-test-runner
description: Design and run fast JVM JUnit unit tests (app/src/test) for pure Android business logic such as T9 search, phone normalization, USSD parsing, OTP extraction, grouping, and formatters before running slow release builds.
---

# Objective

Validate pure Kotlin/Java business logic in Android projects using fast JVM unit tests (`:app:testDebugUnitTest`) without needing an emulator or physical device.

## When to use

- After modifying pure logic in `data/`, `domain/`, parsers, T9 engines, USSD detectors, OTP extractors, call/message aggregators, or duration/date formatters.
- Before running a slower R8 release build (`assembleRelease`).
- Out of scope: instrumented UI tests (`app/src/androidTest`) or carrier/hardware integration tests.

## Inputs

- Required: Android project root and target source files or business rules under test.

## Procedure

1. Identify pure logic units under `app/src/main/java/` and existing tests under `app/src/test/java/`.
2. Add or update focused JUnit 4 tests covering normal cases, edge cases (accents/diacritics, empty/blank input, partial digit matches, international prefixes, duplicate or out-of-order inputs, boundary values), using synthetic test data only.
3. Run the JVM unit test task using `./gradlew` (or the resolved local `gradle` binary):
   ```bash
   <gradle> :app:testDebugUnitTest
   ```
4. If any test fails, inspect the exact failure report in `app/build/test-results/testDebugUnitTest/`, fix the defect in the pure logic (never weaken assertions to hide a bug), and re-run until all tests pass.

## Outputs

Report exact command executed, total tests passed/failed/skipped, and which edge cases are covered.

## Constraints

- Keep tests deterministic and independent of device locale, timezone, or network access.
- Do not present JVM unit tests as proof of Android framework or OEM runtime behavior.
