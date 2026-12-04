# Memoria de usuario

En Claude Code, coloca cada hecho en un archivo privado de la memoria automática. Rellena un documento como este por hecho:

```markdown
---
name: {{nombre breve}}
description: {{cuándo conviene recordar el hecho}}
type: {{user para perfil o feedback para preferencias y correcciones}}
---

{{hecho confirmado por el usuario y contexto mínimo para aplicarlo}}
```

Añade al MEMORY.md privado una entrada por hecho con el formato `- [Nombre](archivo.md) — resumen breve`. Usa solo el rol, idioma, preferencias o correcciones confirmadas que sirvan en sesiones futuras.
