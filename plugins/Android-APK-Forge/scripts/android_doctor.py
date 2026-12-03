#!/usr/bin/env python3
"""Deterministic Android project and toolchain inspector.

Exit codes:
  0: Project valid and required checks passed (or unavailable tools reported without fatal failure)
  1: Operational error or missing critical project/toolchain requirements
  2: Invalid CLI arguments or nonexistent project path
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


def parse_version_tuple(name: str) -> tuple[int, ...]:
    parts = re.findall(r"\d+", name)
    return tuple(int(p) for p in parts) if parts else (0,)


def run_cmd(cmd: list[str], cwd: Path | None = None, timeout: int = 15) -> dict:
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(cwd) if cwd else None,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        output = (proc.stdout or proc.stderr or "").strip()
        first_line = output.splitlines()[0] if output else ""
        return {
            "status": "passed" if proc.returncode == 0 else "failed",
            "command": cmd,
            "exit_code": proc.returncode,
            "detail": first_line,
        }
    except FileNotFoundError:
        return {
            "status": "unavailable",
            "command": cmd,
            "exit_code": None,
            "detail": "Executable not found",
        }
    except subprocess.TimeoutExpired:
        return {
            "status": "failed",
            "command": cmd,
            "exit_code": None,
            "detail": f"Command timed out after {timeout}s",
        }


def find_sdk_dir(project_dir: Path) -> Path | None:
    local_props = project_dir / "local.properties"
    if local_props.is_file():
        for line in local_props.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()
            if line.startswith("sdk.dir="):
                raw = line.split("=", 1)[1].strip().replace("\\:", ":").replace("\\\\", "\\")
                candidate = Path(raw)
                if candidate.is_dir():
                    return candidate
    for env_var in ("ANDROID_SDK_ROOT", "ANDROID_HOME"):
        val = os.environ.get(env_var)
        if val and Path(val).is_dir():
            return Path(val)
    default_sdk = Path.home() / "Android" / "Sdk"
    if default_sdk.is_dir():
        return default_sdk
    return None


def find_gradle(project_dir: Path) -> tuple[str | None, str]:
    wrapper = project_dir / "gradlew"
    if wrapper.is_file():
        return str(wrapper), "wrapper"
    in_path = shutil.which("gradle")
    if in_path:
        return in_path, "path"
    local_base = Path.home() / ".local" / "share" / "gradle"
    if local_base.is_dir():
        candidates = sorted(
            local_base.glob("gradle-*/bin/gradle"),
            key=lambda p: parse_version_tuple(p.parent.parent.name),
            reverse=True,
        )
        for cand in candidates:
            if cand.is_file():
                return str(cand), "local-share"
    return None, "missing"


def find_build_tool(sdk_dir: Path | None, tool_name: str) -> str | None:
    if sdk_dir and (sdk_dir / "build-tools").is_dir():
        versions = sorted(
            (p for p in (sdk_dir / "build-tools").iterdir() if p.is_dir()),
            key=lambda p: parse_version_tuple(p.name),
            reverse=True,
        )
        for ver_dir in versions:
            tool = ver_dir / tool_name
            if tool.is_file():
                return str(tool)
    return shutil.which(tool_name)


def parse_sdk_levels(project_dir: Path) -> dict[str, str | None]:
    levels: dict[str, str | None] = {
        "compileSdk": None,
        "minSdk": None,
        "targetSdk": None,
        "applicationId": None,
    }
    patterns = {
        "compileSdk": re.compile(r"\bcompileSdk\s*(?:=|\s)\s*(\d+)"),
        "minSdk": re.compile(r"\bminSdk\s*(?:=|\s)\s*(\d+)"),
        "targetSdk": re.compile(r"\btargetSdk\s*(?:=|\s)\s*(\d+)"),
        "applicationId": re.compile(r'\bapplicationId\s*(?:=|\s)\s*["\']([^"\']+)["\']'),
    }
    for rel in ("app/build.gradle.kts", "app/build.gradle"):
        path = project_dir / rel
        if path.is_file():
            text = path.read_text(encoding="utf-8", errors="ignore")
            for key, regex in patterns.items():
                match = regex.search(text)
                if match and levels[key] is None:
                    levels[key] = match.group(1)
            break
    return levels


def inspect_project(project_dir: Path) -> dict:
    has_settings = (project_dir / "settings.gradle.kts").is_file() or (
        project_dir / "settings.gradle"
    ).is_file()
    sdk_dir = find_sdk_dir(project_dir)
    gradle_bin, gradle_source = find_gradle(project_dir)
    java_bin = shutil.which("java")
    adb_bin = (
        str(sdk_dir / "platform-tools" / "adb")
        if sdk_dir and (sdk_dir / "platform-tools" / "adb").is_file()
        else shutil.which("adb")
    )
    aapt2_bin = find_build_tool(sdk_dir, "aapt2")
    apksigner_bin = find_build_tool(sdk_dir, "apksigner")
    zipalign_bin = find_build_tool(sdk_dir, "zipalign")

    checks = []
    checks.append(
        {
            "name": "gradle-settings",
            "status": "passed" if has_settings else "failed",
            "command": [],
            "exit_code": 0 if has_settings else 1,
            "detail": "Found settings.gradle(.kts)" if has_settings else "Missing settings.gradle(.kts)",
        }
    )

    if java_bin:
        java_res = run_cmd([java_bin, "-version"])
        java_res["name"] = "java"
        checks.append(java_res)
    else:
        checks.append(
            {
                "name": "java",
                "status": "unavailable",
                "command": ["java", "-version"],
                "exit_code": None,
                "detail": "java not found in PATH",
            }
        )

    if gradle_bin:
        gradle_res = run_cmd([gradle_bin, "--version"], cwd=project_dir, timeout=25)
        gradle_res["name"] = "gradle"
        checks.append(gradle_res)
    else:
        checks.append(
            {
                "name": "gradle",
                "status": "unavailable",
                "command": ["gradle", "--version"],
                "exit_code": None,
                "detail": "Neither gradlew nor local gradle found",
            }
        )

    sdk_levels = parse_sdk_levels(project_dir)
    platforms = []
    if sdk_dir and (sdk_dir / "platforms").is_dir():
        platforms = sorted(p.name for p in (sdk_dir / "platforms").iterdir() if p.is_dir())

    compile_sdk = sdk_levels.get("compileSdk")
    if compile_sdk:
        expected_platform = f"android-{compile_sdk}"
        platform_ok = expected_platform in platforms
        checks.append(
            {
                "name": "compile-sdk-installed",
                "status": "passed" if platform_ok else ("unavailable" if not sdk_dir else "failed"),
                "command": [],
                "exit_code": 0 if platform_ok else 1,
                "detail": (
                    f"{expected_platform} installed"
                    if platform_ok
                    else f"{expected_platform} missing in SDK platforms"
                ),
            }
        )

    return {
        "project": str(project_dir.resolve()),
        "sdk_dir": str(sdk_dir) if sdk_dir else None,
        "installed_platforms": platforms,
        "sdk_levels": sdk_levels,
        "tools": {
            "gradle": {"path": gradle_bin, "source": gradle_source},
            "java": java_bin,
            "adb": adb_bin,
            "aapt2": aapt2_bin,
            "apksigner": apksigner_bin,
            "zipalign": zipalign_bin,
        },
        "checks": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect an Android project and its local toolchain.")
    parser.add_argument("--project", required=True, help="Path to Android project root")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON to stdout")
    args = parser.parse_args(argv)

    project_dir = Path(args.project)
    if not project_dir.is_dir():
        print(f"Invalid project directory: {project_dir}", file=sys.stderr)
        return 2

    report = inspect_project(project_dir)
    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"Project: {report['project']}")
        print(f"SDK: {report['sdk_dir'] or 'not found'}")
        print(f"Gradle: {report['tools']['gradle']['path'] or 'not found'} ({report['tools']['gradle']['source']})")
        for check in report["checks"]:
            print(f"- [{check['status']}] {check['name']}: {check['detail']}")

    has_failure = any(c["status"] == "failed" for c in report["checks"])
    return 1 if has_failure else 0


if __name__ == "__main__":
    sys.exit(main())
