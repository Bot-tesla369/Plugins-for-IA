# 🧠 Continuidad

Marketplace personal de plugins para ChatGPT, Codex y Claude.

- Uso y estructura: [README principal](../README.md).
- Mapa y cosas a tener en cuenta: [Estructura](ESTRUCTURA.md).
- Cambios y comprobaciones: [Registro](REGISTRO.md).
- Prueba local: [creator-skill](../.agents/skills/creator-skill/SKILL.md), independiente de los plugins. Claude Code la lee por el enlace `.claude/skills/creator-skill`.

Estado en Claude: `creator-skill` aparece en la cuenta (subida a mano; esa copia no se actualiza sola). Sigue el enlace personal en `~/.claude/skills/`.

Mod `plan-usage`: [uso y pruebas](../README.md#mod-plan-usage).

Pendiente:

- Probar «prueba creator-skill» en un chat nuevo de ChatGPT o Codex (el usuario ya la ve en su catálogo).
- Decidir si se quita el enlace personal de `creator-skill` para no duplicarla.
- Comprobar en la app de Claude las barras de `plan-usage`.
- Corregir los [desajustes detectados](ESTRUCTURA.md#desajustes-detectados-sin-corregir) y valorar un `.gitignore`.

Esta wiki conserva contexto en archivos; el asistente debe consultarla para usarlo.
