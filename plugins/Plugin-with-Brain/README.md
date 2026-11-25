# Plugin with Brain

Plugin with Brain is a set of four AI skills for turning reference material and project requirements into maintainable plugins, skills, and agent instructions.

## Objective

Use the plugin to extract useful rules from books, Markdown notes, and documentation, decide where those rules belong, and turn them into instructions with observable checks.

## Features

- **analyze-sources** captures findings, source locations, conditions, and proposed uses.
- **agents** defines or improves persistent instructions for an AI agent.
- **skill** authors, evaluates, and revises individual skills.
- **plugin** designs or reviews package structure, manifests, and documentation, and diagnoses marketplace URLs, credential prompts, and loading failures.

## Requirements and usage

Use a host that supports portable Agent Plugins packages and discovers skills under `skills/`. This package contains Markdown instructions and a JSON manifest. Any tools needed to inspect sources, edit target files, or run checks depend on the host and the specific task.

After importing the package, describe the desired change and provide the relevant files or source material. For example, ask “Use my Markdown notes to draft a skill for checking SQL join cardinality,” or “Review this plugin structure and suggest the smallest changes needed.”

For GitHub marketplace instructions, use suffix-free shorthand such as `owner/repository` or a full HTTPS URL such as `https://github.com/owner/repository.git`. Do not recommend `owner/repository.git` as shorthand: some clients append another `.git` and request credentials for the resulting invalid URL. Verify the generated URL before treating a prompt as an authentication requirement. See the [installation checks](skills/plugin/references/installation-and-marketplaces.md) for diagnosis, schema warnings, and verification cases.

## Architecture

Each skill owns one part of the workflow and can be used by itself. `plugin.json` describes the portable package; `.codex-plugin/plugin.json` provides its native Codex manifest. Both identify version **0.1.1**. The repository's AI_Customization.md informed the design, and the packaged instructions are self-contained.

The manifests omit optional remote schema declarations so editor checks do not depend on an external schema download. Local JSON parsing and actual host installation are separate checks. A marketplace catalog must point to this package; adding a native manifest does not register a marketplace or update an existing cached installation.

Use fenced `txt` blocks for file trees, architecture diagrams, nodes, and execution paths. Label branch conditions and distinguish examples from observed execution.

## Limitations

Host import and skill activation require verification on the destination platform.

Public HTTPS downloads should be tested without interactive credentials. Private repositories, SSH access, pushes, and connected services may legitimately require authentication. This plugin does not change Git credentials or apply machine-wide Git settings automatically. Source edits, active installation updates, and remote publication must be reported separately.

## File index

```txt
plugin-with-brain/
├── README.md
├── plugin.json
├── .codex-plugin/plugin.json
└── skills/
    ├── agents/SKILL.md
    ├── analyze-sources/SKILL.md
    ├── plugin/
    │   ├── SKILL.md
    │   └── references/installation-and-marketplaces.md
    └── skill/SKILL.md
```
