# Anatomía de una skill

- `SKILL.md` empieza con un bloque YAML delimitado por `---`. `name` coincide con la carpeta, usa kebab-case y ocupa hasta 64 caracteres. `description` es una cadena que describe la tarea y cuándo aplica. La especificación acepta hasta 1024 caracteres y el validador de este repositorio exige menos de 1024.
- Añade campos opcionales como `compatibility` o `metadata` solo si el agente los admite y necesitas transmitir un requisito concreto.
- El agente usa la descripción para elegir la skill. Al cargarla, lee el procedimiento de `SKILL.md`. Conserva ahí las reglas que deciden el flujo y enlaza el detalle que se consulta en un paso específico.
- Para el validador local, coloca `name` y `description` como claves de primer nivel. Usa enlaces Markdown a archivos, con la ruta relativa a `SKILL.md` y entre ángulos si contiene espacios.

[Especificación de Agent Skills](https://agentskills.io/specification)
