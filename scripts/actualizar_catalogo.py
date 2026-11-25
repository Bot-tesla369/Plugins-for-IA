#!/usr/bin/env python3
"""Regenera el catálogo usando solo las carpetas de plugins/ (sin red ni IA)."""
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CATALOGO = ROOT / ".agents" / "plugins" / "marketplace.json"


def main():
    entradas = []
    nombres = set()
    for carpeta in sorted((ROOT / "plugins").iterdir()):
        if not carpeta.is_dir() or carpeta.name.startswith("."):
            continue
        if carpeta.is_symlink():
            raise ValueError(f"No se admiten enlaces simbólicos: {carpeta.name}")
        manifiesto = carpeta / "plugin.json"
        if not manifiesto.is_file():
            manifiesto = carpeta / ".codex-plugin" / "plugin.json"
        if not manifiesto.is_file():
            raise ValueError(f"Falta plugin.json o .codex-plugin/plugin.json en {carpeta.name}")
        datos = json.loads(manifiesto.read_text(encoding="utf-8"))
        nombre = datos.get("name")
        if not isinstance(nombre, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", nombre):
            raise ValueError(f"Nombre inválido en {manifiesto}: usa minúsculas y guiones")
        if nombre in nombres:
            raise ValueError(f"Nombre de plugin duplicado: {nombre}")
        nombres.add(nombre)
        entradas.append({
            "name": nombre,
            "source": {"source": "local", "path": "./" + carpeta.relative_to(ROOT).as_posix()},
            "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
            "category": "Productivity",
        })
    contenido = json.dumps({"name": "plugins-ia", "plugins": entradas}, ensure_ascii=False, indent=2) + "\n"
    if not CATALOGO.exists() or CATALOGO.read_text(encoding="utf-8") != contenido:
        CATALOGO.parent.mkdir(parents=True, exist_ok=True)
        temporal = CATALOGO.with_suffix(".json.tmp")
        temporal.write_text(contenido, encoding="utf-8")
        temporal.replace(CATALOGO)
    print(f"Catálogo actualizado: {len(entradas)} plugins. {CATALOGO}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, AttributeError) as error:
        print(f"No se actualizó el catálogo: {error}", file=sys.stderr)
        sys.exit(1)
