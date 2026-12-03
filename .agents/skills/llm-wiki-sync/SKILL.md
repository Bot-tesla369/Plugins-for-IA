---
name: llm-wiki-sync
description: Synchronize a project's llm-wiki/ documentation (README.md, ESTRUCTURA.md, REGISTRO.md, ESTADO.md) with verified APK metadata, exact file trees, test/lint counts, and release notes at the end of an iteration.
---

# Objective

Keep each project's `llm-wiki/` accurate and traceable to real files on disk, observed APK metadata, and actually executed verification commands.

## When to use

- Closing an iteration, release, or significant structural change in a project that maintains `llm-wiki/`.
- Updating release notes and project summary tables after a verified APK build.
- Out of scope: compilation without documentation changes, or inventing metrics that were not executed.

## Inputs

- Required: project root containing `llm-wiki/` (and optional verified APK path + build/test output).

## Procedure

1. Read existing files in `llm-wiki/` (`README.md`, `ESTRUCTURA.md`, `REGISTRO.md`, and `ESTADO.md` / `DECISIONES.md` if present) to preserve the project's structure and tone.
2. Gather only observed facts from disk and executed commands:
   - Exact APK filename, size in bytes/MB, `versionName` (`versionCode`), `applicationId`, `minSdk`/`targetSdk`, and signature status.
   - Real directory tree (no ghost files or deleted paths).
   - Exact verification results, distinguishing JVM unit tests, lint, binary APK checks, emulator tests, and physical device tests.
3. Update the relevant `llm-wiki/` files:
   - `README.md`: current version, artifact metadata, and key commands.
   - `ESTRUCTURA.md`: updated tree and component map if files changed.
   - `REGISTRO.md`: dated entry with changes made, checks executed, and explicit pending checks.
   - `ESTADO.md` / `DECISIONES.md`: update only if next steps or lasting technical decisions changed.
4. Check all relative Markdown links inside `llm-wiki/` to ensure none are broken.

## Outputs

List updated `llm-wiki/` files, verified metrics recorded, broken-link check result, and any checks still pending.

## Constraints

- Never fabricate test counts, APK sizes, or device verifications; mark untested stages explicitly as pending.
- Never copy personal paths, credentials, or private user data into public repository wikis.
