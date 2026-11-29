# Marketplace de plugins para IA

Catálogo personal de plugins para ChatGPT, Codex y Claude, mantenido en un único repositorio.

## Plugins incluidos

| Plugin | Finalidad |
| --- | --- |
| Learning with Brain | Seleccionar vocabulario en inglés, consultar diccionarios incluidos y preparar tarjetas de Anki. |
| Plugin with Brain | Diseñar, revisar y mejorar plugins, habilidades e instrucciones para agentes de IA. |
| Plan Usage (solo Claude Code) | Ver cuánto queda de los límites de 5 horas y semanal, y cuándo se restablecen. |

## Añadir el marketplace en ChatGPT y Codex

En Complementos, abre Añadir → Añadir marketplace de plugins.

### Desde GitHub

- **Origen:** `Bot-tesla369/Plugins-for-IA`
- **Referencia de Git:** `main`
- **Rutas dispersas:** dejar vacío.

También puedes usar como origen la URL completa:

```text
https://github.com/Bot-tesla369/Plugins-for-IA.git
```

El repositorio es público: su descarga por HTTPS no requiere usuario ni contraseña.
No escribas `Bot-tesla369/Plugins-for-IA.git` como nombre abreviado: la aplicación
puede añadir otra terminación y tratar de clonar `Plugins-for-IA.git.git`.
Si aparece un diálogo de credenciales al usar ese origen incorrecto, cancélalo
y vuelve a añadir el marketplace con uno de los dos formatos anteriores.

### Desde la carpeta local

En la misma ventana, usa como origen:

```text
/home/danielromero/GitHip/Plugins for IA/
```

No hace falta introducir credenciales para leer una carpeta local. Esta opción usa
los archivos locales; no descarga las actualizaciones de GitHub.

Después de añadir la fuente, elige e instala los plugins que quieras utilizar.
Añadir el marketplace no instala automáticamente todos sus plugins.

## Añadir el marketplace en Claude

En la aplicación de escritorio, abre Plugins → Agregar → Agregar marketplace, usa
`Bot-tesla369/Plugins-for-IA` como URL y pulsa Sincronizar. Después instala los
plugins que quieras e inicia una sesión nueva. Si aparece **Agregar a esta
computadora**, púlsalo para descargar el plugin en este equipo.

Si ya los tenías instalados y solo aparecen como **Agregado**, quita antes el
marketplace local (también desinstala sus plugins) y reinicia la app:

```bash
claude plugin marketplace remove plugins-ia
```

Alternativa solo para este equipo, desde Claude Code (no añade nada a tu cuenta):

```text
/plugin marketplace add Bot-tesla369/Plugins-for-IA
/plugin install learning-with-brain@plugins-ia
/plugin install plugin-with-brain@plugins-ia
```

## Mod Plan Usage

Muestra sobre el cuadro de mensaje el porcentaje usado de cada límite y el tiempo
que falta para que se restablezca, en la hora local. Es un mod de Claude Code
(terminal y pestaña Code de la app); no funciona en ChatGPT, Codex ni en el chat de
claude.ai.

```bash
claude plugin install plan-usage@plugins-ia
```

Después abre una sesión nueva. Escribe `/uso` para ver el detalle y
`/uso ocultar` para quitar las barras.

- Los datos aparecen tras la primera respuesta de Claude y requieren una suscripción.
- Se actualizan con cada respuesta; la cuenta atrás, cada minuto. El consumo hecho
  en otros dispositivos se refleja con la siguiente respuesta.
- Para probar cambios: `claude plugin validate plugins/Plan-Usage` y
  `claude plugin test plugins/Plan-Usage`.

## Skills sueltas (sin plugin)

Cada skill se escribe una sola vez en `.agents/skills/<nombre>/`, que leen ChatGPT y
Codex. Para Claude Code, crea un enlace simbólico desde la raíz del repositorio:

```bash
ln -s ../../.agents/skills/<nombre> .claude/skills/<nombre>
```

Así aparecen al trabajar dentro de este repositorio. Para usar una en todos tus
proyectos de este equipo, enlázala también en tus skills personales (ejecuta desde
la raíz del repositorio):

```bash
ln -s "$PWD/.agents/skills/<nombre>" ~/.claude/skills/<nombre>
```

El enlace usa el mismo archivo, por lo que no hay copias que mantener. Si mueves el
repositorio, hay que recrearlo. No sube la skill a tu cuenta de claude.ai ni la
lleva a otros dispositivos.

## Estructura

```text
.agents/plugins/marketplace.json   Catálogo generado para ChatGPT y Codex
.claude-plugin/marketplace.json    Catálogo generado para Claude
plugins/<plugin>/plugin.json       Manifiesto principal de cada plugin
plugins/<plugin>/.claude-plugin/   Manifiesto generado para Claude
plugins/<plugin>/skills/           Habilidades compartidas por todas las plataformas
plugins/<mod>/hooks/               Código de un mod de Claude Code
.agents/skills/<skill>/            Skills sueltas
.claude/skills/<skill>             Enlace a la skill suelta para Claude Code
scripts/actualizar_catalogo.py     Generador de los catálogos
README.md                          Esta guía
```

En Dolphin, pulsa Ctrl+H para ver las carpetas ocultas `.agents` y `.claude-plugin`.

## Añadir o actualizar plugins

1. Crea o copia cada plugin dentro de `plugins/`.
2. Cada carpeta debe contener `plugin.json` o `.codex-plugin/plugin.json`.
   Si existen ambos, el generador lee primero el manifiesto raíz. Una carpeta que
   solo tenga `.claude-plugin/plugin.json` se publica únicamente para Claude.
3. El campo `name` debe ser único, en minúsculas y separado por guiones.
4. Ejecuta:

```bash
cd "/home/danielromero/GitHip/Plugins for IA"
python3 scripts/actualizar_catalogo.py
```

El generador incluye todas las carpetas válidas de `plugins/` y reemplaza las
entradas de ambos catálogos. No edites sus entradas manualmente si vas a regenerarlos.
En el manifiesto de Claude de cada plugin copia `name`, `version`, `description`
y `license` desde el manifiesto principal; conserva los demás campos que añadas.
Si encuentra un manifiesto inválido o nombres duplicados, no actualiza los catálogos.
No valida por completo la implementación de cada plugin.

5. Revisa los cambios en VS Code, crea un commit y sincroniza con GitHub.
6. Refresca la fuente del marketplace en la aplicación cuando corresponda.
   Para cambios locales, puede ser necesario reiniciar la aplicación y abrir un chat nuevo.

El script no se ejecuta solo, no publica en GitHub ni instala plugins.
Modificar únicamente el contenido de un plugin no suele cambiar su entrada del catálogo.
Para que Claude detecte una actualización de un plugin ya instalado, sube su
`version` en el manifiesto principal y vuelve a ejecutar el script.

## Acceso y autenticación

Descargar este repositorio público y publicar cambios son operaciones diferentes.
La descarga pública funciona sin credenciales; subir cambios a GitHub requiere
autenticación con permisos de escritura. Esta configuración no desactiva la
autenticación de tu cuenta ni guarda contraseñas en el repositorio.
Cada plugin o servicio conectado puede tener sus propios requisitos de acceso.

## Colaboradores y asistencia de IA

Proyecto mantenido por [Bot-tesla369](https://github.com/Bot-tesla369), con
contribuciones asistidas por **Claude (Anthropic)** y **Codex (OpenAI)**.
La asistencia de IA se acredita en los commits correspondientes mediante
`Co-Authored-By`.

## Licencias

Consulta los avisos y las licencias de cada plugin y de sus recursos.
Que el repositorio sea público no otorga por sí solo una licencia general sobre su contenido.

## Documentación

- [Continuidad del proyecto](llm-wiki/README.md)
- [Skill local de prueba](.agents/skills/creator-skill/SKILL.md): prueba de descubrimiento local; no forma parte del marketplace.
- [Crear y mantener un marketplace](https://developers.openai.com/plugins/build/plugins#build-your-own-curated-plugin-list)
- [Registrar y actualizar fuentes](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli)
- [Marketplaces de plugins en Claude Code](https://code.claude.com/docs/en/plugin-marketplaces)
