#!/usr/bin/env python3
"""Regenera los catálogos usando solo las carpetas de plugins/ (sin red ni IA).

Escribe dos catálogos a partir de las mismas carpetas:
- ChatGPT y Codex: .agents/plugins/marketplace.json
- Claude: .claude-plugin/marketplace.json y .claude-plugin/plugin.json en cada plugin

Una carpeta que solo tiene .claude-plugin/plugin.json (por ejemplo, un mod) es
exclusiva de Claude y no entra en el catálogo de ChatGPT y Codex.
"""
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CATALOGO = ROOT / ".agents" / "plugins" / "marketplace.json"
CATALOGO_CLAUDE = ROOT / ".claude-plugin" / "marketplace.json"
NOMBRE = "plugins-ia"
PROPIETARIO = "Bot-tesla369"
# Campos que Claude toma del manifiesto principal de cada plugin.
CAMPOS_CLAUDE = ("name", "version", "description", "license")


def a_json(datos):
    return json.dumps(datos, ensure_ascii=False, indent=2) + "\n"


def escribir(destino, contenido):
    if destino.exists() and destino.read_text(encoding="utf-8") == contenido:
        return
    destino.parent.mkdir(parents=True, exist_ok=True)
    temporal = destino.with_suffix(".json.tmp")
    temporal.write_text(contenido, encoding="utf-8")
    temporal.replace(destino)


def main():
    entradas = []
    entradas_claude = []
    manifiestos_claude = []
    nombres = set()
    for carpeta in sorted((ROOT / "plugins").iterdir()):
        if not carpeta.is_dir() or carpeta.name.startswith("."):
            continue
        if carpeta.is_symlink():
            raise ValueError(f"No se admiten enlaces simbólicos: {carpeta.name}")
        manifiesto = carpeta / "plugin.json"
        if not manifiesto.is_file():
            manifiesto = carpeta / ".codex-plugin" / "plugin.json"
        solo_claude = not manifiesto.is_file()
        if solo_claude:
            manifiesto = carpeta / ".claude-plugin" / "plugin.json"
        if not manifiesto.is_file():
            raise ValueError(f"Falta un manifiesto plugin.json en {carpeta.name}")
        datos = json.loads(manifiesto.read_text(encoding="utf-8"))
        nombre = datos.get("name")
        if not isinstance(nombre, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", nombre):
            raise ValueError(f"Nombre inválido en {manifiesto}: usa minúsculas y guiones")
        if nombre in nombres:
            raise ValueError(f"Nombre de plugin duplicado: {nombre}")
        nombres.add(nombre)
        ruta = "./" + carpeta.relative_to(ROOT).as_posix()
        if not solo_claude:
            entradas.append({
                "name": nombre,
                "source": {"source": "local", "path": ruta},
                "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                "category": "Productivity",
            })

        entrada_claude = {"name": nombre, "source": ruta}
        if "description" in datos:
            entrada_claude["description"] = datos["description"]
        entradas_claude.append(entrada_claude)

        # Conserva lo que se haya añadido a mano para Claude (autor, hooks, etc.).
        destino = carpeta / ".claude-plugin" / "plugin.json"
        claude = json.loads(destino.read_text(encoding="utf-8")) if destino.is_file() else {}
        claude.update({campo: datos[campo] for campo in CAMPOS_CLAUDE if campo in datos})
        claude.setdefault("author", {"name": PROPIETARIO})
        manifiestos_claude.append((destino, a_json(claude)))

    # Se escribe solo después de validar todos los plugins.
    for destino, contenido in manifiestos_claude:
        escribir(destino, contenido)
    escribir(CATALOGO, a_json({"name": NOMBRE, "plugins": entradas}))
    escribir(CATALOGO_CLAUDE, a_json({
        "name": NOMBRE,
        "owner": {"name": PROPIETARIO},
        "description": "Catálogo personal de plugins para IA.",
        "plugins": entradas_claude,
    }))
    print(f"Catálogos actualizados: {len(entradas_claude)} en Claude, {len(entradas)} en ChatGPT y Codex.")
    print(f"  ChatGPT y Codex: {CATALOGO}")
    print(f"  Claude:          {CATALOGO_CLAUDE}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, AttributeError) as error:
        print(f"No se actualizaron los catálogos: {error}", file=sys.stderr)
        sys.exit(1)
