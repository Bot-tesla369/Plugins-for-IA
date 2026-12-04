# Tipos de sesión

| Evidencia | Instrucciones de proyecto | Wiki | Memoria de usuario |
| --- | --- | --- | --- |
| Chat general sin carpeta de trabajo asignada | Ninguna | Ninguna | Mecanismo nativo, si está disponible |
| Carpeta abierta en el equipo del usuario, incluso con remoto Git | `CLAUDE.md` en Claude Code o `AGENTS.md` en Codex | Completar la wiki existente o crear `Wiki/` | Mecanismo nativo, si está disponible |
| Entorno de ejecución alojado, con checkout temporal o repo cloud | `CLAUDE.md` en Claude Code o `AGENTS.md` en Codex | Omitir la inicialización | Mecanismo nativo, si está disponible |

Para clasificar la sesión, usa el entorno que indica el cliente, el directorio asignado y el contexto del usuario. La presencia de `origin` por sí sola indica dónde se sincroniza Git.

Si el proyecto ya comparte `AGENTS.md` y pide habilitar Claude Code, un `CLAUDE.md` con `@AGENTS.md` permite reutilizar el archivo existente. Si Claude Code inicia un proyecto vacío, sus instrucciones van directamente en `CLAUDE.md`.

## Memoria personal

- **Claude Code.** Usa `/memory` para identificar la carpeta real y comprobar que la memoria automática esté habilitada. La ubicación predeterminada es `~/.claude/projects/<proyecto>/memory/`. Si `MEMORY.md` está vacío, inicia un archivo por hecho confirmado y una línea por hecho en el índice. Si existe contenido, conserva sus entradas y añade solo las que falten. [Documentación de memoria de Claude Code](https://code.claude.com/docs/en/memory#storage-location)
- **Otros clientes.** Usa el mecanismo de memoria personal que exponga el cliente actual. Si careces de acceso, informa de ello y deja la memoria pendiente. Mantén las preferencias personales fuera del repositorio.
