"""Genera un ZIP reproducible por skill a partir de sus fuentes."""

import os
from pathlib import Path
import stat
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".agents" / "skills"
OUTPUT = ROOT / "skills"


def skill_files() -> dict[str, list[Path]]:
    listing = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z",
         "--", ".agents/skills/"],
        cwd=ROOT,
    )
    skills: dict[str, list[Path]] = {}
    for name in sorted(set(listing.split(b"\0")) - {b""}):
        path = ROOT / os.fsdecode(name)
        relative = path.relative_to(SOURCE)
        if len(relative.parts) < 2:
            continue
        if path.resolve() != path:
            raise ValueError(f"La skill contiene un enlace simbólico: {relative}")
        if path.is_file():
            skills.setdefault(relative.parts[0], []).append(path)

    if not skills:
        raise ValueError(f"No se encontraron skills en {SOURCE.relative_to(ROOT)}")
    for name, files in skills.items():
        if SOURCE / name / "SKILL.md" not in files:
            raise ValueError(f"Falta SKILL.md en {name}")
    return skills


def main() -> None:
    skills = skill_files()
    OUTPUT.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=OUTPUT) as staging:
        packages = []
        for name, files in skills.items():
            package = Path(staging) / f"{name}.zip"
            with ZipFile(package, "w") as archive:
                for path in files:
                    entry = ZipInfo(path.relative_to(SOURCE).as_posix())
                    entry.create_system = 3  # Unix
                    entry.external_attr = (stat.S_IFREG | stat.S_IMODE(path.stat().st_mode)) << 16
                    archive.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED)
            packages.append(package)
        for package in packages:
            target = OUTPUT / package.name
            package.replace(target)
            print(target.relative_to(ROOT))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        raise SystemExit(str(error)) from error
