---
name: new-project
description: Inicializa un proyecto en Codex o Claude Code y prepara la memoria de usuario en una primera sesión, incluso en un chat sin carpeta.
---

# Iniciar un proyecto

1. Identifica el agente actual y el tipo de sesión con [la tabla de decisión](references/tipos-de-sesion.md). Confirma la raíz antes de escribir. Si falta un dato que cambia los archivos que se crearán, pregunta solo por ese dato.
2. En un proyecto nuevo, toma [la plantilla CLAUDE.md](templates/CLAUDE.template.md) para Claude Code o [la plantilla AGENTS.md](templates/AGENTS.template.md) para Codex. Crea únicamente el archivo que corresponde al agente. Completa propósito, alcance y verificaciones conocidas. Si ya existen instrucciones, conserva su nombre y contenido e integra solo las secciones que falten.
3. Si el proyecto local ya tiene una wiki, completa sus páginas existentes y respeta sus convenciones. Para una wiki nueva, crea `Wiki/` solo con las plantillas del [README](templates/Wiki/README.md) y el [registro](templates/Wiki/REGISTRO.md). En una sesión cloud, omite inicializar la wiki.
4. Si el cliente ofrece memoria de usuario y permite escribir en ella, usa [la plantilla de memoria](templates/memory-usuario.template.md) para guardar únicamente hechos duraderos confirmados. Revisa el índice existente antes de añadir nada.
5. Verifica el archivo de instrucciones, las rutas del índice y que el repositorio esté libre de archivos de memoria personal. Informa qué creaste, qué completaste y qué depende de funciones no disponibles. Una segunda ejecución con la misma información debe conservar los archivos y evitar entradas duplicadas.
