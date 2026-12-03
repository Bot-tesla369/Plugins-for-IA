#!/usr/bin/env python3
"""Deterministic APK binary inspector and comparator.

Exit codes:
  0: Inspection completed and all available checks passed
  1: One or more checks failed (e.g., invalid signature, bad alignment, invalid zip)
  2: Invalid CLI arguments or nonexistent APK path
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import zipfile


def parse_version_tuple(name: str) -> tuple[int, ...]:
    parts = re.findall(r"\d+", name)
    return tuple(int(p) for p in parts) if parts else (0,)


def find_sdk_dir() -> Path | None:
    for env_var in ("ANDROID_SDK_ROOT", "ANDROID_HOME"):
        val = os.environ.get(env_var)
        if val and Path(val).is_dir():
            return Path(val)
    default_sdk = Path.home() / "Android" / "Sdk"
    if default_sdk.is_dir():
        return default_sdk
    return None


def find_build_tool(tool_name: str) -> str | None:
    sdk_dir = find_sdk_dir()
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


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run_tool(cmd: list[str], timeout: int = 30) -> tuple[int | None, str, str]:
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        return proc.returncode, proc.stdout, proc.stderr
    except FileNotFoundError:
        return None, "", "Executable not found"
    except subprocess.TimeoutExpired:
        return -1, "", f"Timed out after {timeout}s"


def parse_badging(text: str) -> dict:
    meta: dict = {
        "applicationId": None,
        "versionCode": None,
        "versionName": None,
        "label": None,
        "minSdk": None,
        "targetSdk": None,
        "permissions": [],
    }
    pkg_match = re.search(
        r"package:\s+name='([^']+)'\s+versionCode='([^']*)'\s+versionName='([^']*)'",
        text,
    )
    if pkg_match:
        meta["applicationId"] = pkg_match.group(1)
        meta["versionCode"] = pkg_match.group(2)
        meta["versionName"] = pkg_match.group(3)
    label_match = re.search(r"application-label:'([^']*)'", text)
    if label_match:
        meta["label"] = label_match.group(1)
    min_match = re.search(r"sdkVersion:'([^']*)'", text)
    if min_match:
        meta["minSdk"] = min_match.group(1)
    target_match = re.search(r"targetSdkVersion:'([^']*)'", text)
    if target_match:
        meta["targetSdk"] = target_match.group(1)
    meta["permissions"] = sorted(
        set(re.findall(r"uses-permission:\s+name='([^']+)'", text))
    )
    return meta


def parse_cert_sha256(text: str) -> str | None:
    match = re.search(r"certificate SHA-256 digest:\s*([0-9a-fA-F]+)", text)
    return match.group(1).lower() if match else None


def inspect_single_apk(apk_path: Path) -> dict:
    checks = []
    size_bytes = apk_path.stat().st_size
    digest = sha256_file(apk_path)

    is_zip = zipfile.is_zipfile(apk_path)
    native_abis: list[str] = []
    if is_zip:
        with zipfile.ZipFile(apk_path, "r") as zf:
            abis = set()
            for member in zf.namelist():
                if member.startswith("lib/") and member.endswith(".so"):
                    parts = member.split("/")
                    if len(parts) >= 3:
                        abis.add(parts[1])
            native_abis = sorted(abis)
        checks.append(
            {
                "name": "zip-structure",
                "status": "passed",
                "command": [],
                "exit_code": 0,
                "detail": "Valid ZIP/APK container",
            }
        )
    else:
        checks.append(
            {
                "name": "zip-structure",
                "status": "failed",
                "command": [],
                "exit_code": 1,
                "detail": "File is not a valid ZIP archive",
            }
        )

    metadata: dict = {
        "applicationId": None,
        "versionCode": None,
        "versionName": None,
        "label": None,
        "minSdk": None,
        "targetSdk": None,
        "permissions": [],
        "has_internet_permission": None,
        "native_abis": native_abis,
        "cert_sha256": None,
    }

    aapt2 = find_build_tool("aapt2")
    if aapt2:
        cmd = [aapt2, "dump", "badging", str(apk_path)]
        rc, out, err = run_tool(cmd)
        if rc == 0:
            parsed = parse_badging(out)
            metadata.update(parsed)
            metadata["has_internet_permission"] = (
                "android.permission.INTERNET" in metadata["permissions"]
            )
            checks.append(
                {
                    "name": "aapt2-badging",
                    "status": "passed",
                    "command": cmd,
                    "exit_code": rc,
                    "detail": f"{metadata['applicationId']} v{metadata['versionName']} ({metadata['versionCode']})",
                }
            )
        else:
            checks.append(
                {
                    "name": "aapt2-badging",
                    "status": "failed",
                    "command": cmd,
                    "exit_code": rc,
                    "detail": (err or out).strip().splitlines()[0] if (err or out).strip() else "aapt2 failed",
                }
            )
    else:
        checks.append(
            {
                "name": "aapt2-badging",
                "status": "unavailable",
                "command": ["aapt2", "dump", "badging", str(apk_path)],
                "exit_code": None,
                "detail": "aapt2 not found",
            }
        )

    apksigner = find_build_tool("apksigner")
    if apksigner:
        cmd = [apksigner, "verify", "--verbose", "--print-certs", str(apk_path)]
        rc, out, err = run_tool(cmd)
        combined = "\n".join(part for part in (out, err) if part)
        if rc == 0:
            metadata["cert_sha256"] = parse_cert_sha256(combined)
            checks.append(
                {
                    "name": "apksigner-verify",
                    "status": "passed",
                    "command": cmd,
                    "exit_code": rc,
                    "detail": "Signature verified",
                }
            )
        else:
            checks.append(
                {
                    "name": "apksigner-verify",
                    "status": "failed",
                    "command": cmd,
                    "exit_code": rc,
                    "detail": combined.strip().splitlines()[0] if combined.strip() else "Signature verification failed",
                }
            )
    else:
        checks.append(
            {
                "name": "apksigner-verify",
                "status": "unavailable",
                "command": ["apksigner", "verify", "--verbose", "--print-certs", str(apk_path)],
                "exit_code": None,
                "detail": "apksigner not found",
            }
        )

    zipalign = find_build_tool("zipalign")
    if zipalign:
        cmd = [zipalign, "-c", "-v", "4", str(apk_path)]
        rc, out, err = run_tool(cmd)
        checks.append(
            {
                "name": "zipalign-check",
                "status": "passed" if rc == 0 else "failed",
                "command": cmd,
                "exit_code": rc,
                "detail": "Alignment OK (4-byte)" if rc == 0 else (err or out).strip().splitlines()[-1] if (err or out).strip() else "zipalign failed",
            }
        )
    else:
        checks.append(
            {
                "name": "zipalign-check",
                "status": "unavailable",
                "command": ["zipalign", "-c", "-v", "4", str(apk_path)],
                "exit_code": None,
                "detail": "zipalign not found",
            }
        )

    return {
        "apk": str(apk_path.resolve()),
        "size_bytes": size_bytes,
        "sha256": digest,
        "metadata": metadata,
        "checks": checks,
    }


def compare_reports(current: dict, previous: dict) -> dict:
    cur_m = current["metadata"]
    prev_m = previous["metadata"]
    cur_perms = set(cur_m.get("permissions") or [])
    prev_perms = set(prev_m.get("permissions") or [])
    return {
        "previous_apk": previous["apk"],
        "same_application_id": cur_m.get("applicationId") == prev_m.get("applicationId"),
        "same_certificate": (
            cur_m.get("cert_sha256") is not None
            and cur_m.get("cert_sha256") == prev_m.get("cert_sha256")
        ),
        "version_change": {
            "from": f"{prev_m.get('versionName')} ({prev_m.get('versionCode')})",
            "to": f"{cur_m.get('versionName')} ({cur_m.get('versionCode')})",
        },
        "size_delta_bytes": current["size_bytes"] - previous["size_bytes"],
        "permissions_added": sorted(cur_perms - prev_perms),
        "permissions_removed": sorted(prev_perms - cur_perms),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect an Android APK and optionally compare with a previous APK.")
    parser.add_argument("--apk", required=True, help="Path to the APK file")
    parser.add_argument("--compare", help="Optional path to a previous APK for comparison")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON to stdout")
    args = parser.parse_args(argv)

    apk_path = Path(args.apk)
    if not apk_path.is_file():
        print(f"APK file not found: {apk_path}", file=sys.stderr)
        return 2

    report = inspect_single_apk(apk_path)

    if args.compare:
        prev_path = Path(args.compare)
        if not prev_path.is_file():
            print(f"Comparison APK file not found: {prev_path}", file=sys.stderr)
            return 2
        previous_report = inspect_single_apk(prev_path)
        report["comparison"] = compare_reports(report, previous_report)

    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"APK: {report['apk']}")
        print(f"Size: {report['size_bytes']} bytes | SHA-256: {report['sha256']}")
        for check in report["checks"]:
            print(f"- [{check['status']}] {check['name']}: {check['detail']}")

    has_failure = any(c["status"] == "failed" for c in report["checks"])
    return 1 if has_failure else 0


if __name__ == "__main__":
    sys.exit(main())
