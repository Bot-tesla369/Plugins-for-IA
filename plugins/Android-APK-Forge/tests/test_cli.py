import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
DOCTOR = SCRIPTS_DIR / "android_doctor.py"
INSPECT = SCRIPTS_DIR / "apk_inspect.py"


class AndroidApkForgeCliTests(unittest.TestCase):
    def test_doctor_rejects_missing_directory(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(DOCTOR), "--project", "/nonexistent/android/project", "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 2)

    def test_doctor_reports_valid_minimal_project(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "settings.gradle.kts").write_text('rootProject.name = "Demo"\n', encoding="utf-8")
            app_dir = root / "app"
            app_dir.mkdir()
            (app_dir / "build.gradle.kts").write_text(
                'android {\n  compileSdk = 35\n  defaultConfig {\n    applicationId = "com.example.demo"\n    minSdk = 26\n    targetSdk = 35\n  }\n}\n',
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, str(DOCTOR), "--project", str(root), "--json"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertIn(proc.returncode, (0, 1))
            data = json.loads(proc.stdout)
            self.assertEqual(data["sdk_levels"]["applicationId"], "com.example.demo")
            self.assertEqual(data["sdk_levels"]["compileSdk"], "35")
            self.assertEqual(data["sdk_levels"]["minSdk"], "26")

    def test_inspect_rejects_missing_apk(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(INSPECT), "--apk", "/nonexistent/app.apk", "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 2)

    def test_inspect_fails_on_corrupt_non_zip_apk(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad_apk = Path(tmp) / "broken.apk"
            bad_apk.write_text("not a zip", encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(INSPECT), "--apk", str(bad_apk), "--json"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 1)
            data = json.loads(proc.stdout)
            zip_check = next(c for c in data["checks"] if c["name"] == "zip-structure")
            self.assertEqual(zip_check["status"], "failed")

    def test_inspect_detects_native_abis_in_zip_container(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            fake_apk = Path(tmp) / "demo.apk"
            with zipfile.ZipFile(fake_apk, "w") as zf:
                zf.writestr("lib/arm64-v8a/libdemo.so", b"ELF")
            proc = subprocess.run(
                [sys.executable, str(INSPECT), "--apk", str(fake_apk), "--json"],
                capture_output=True,
                text=True,
                check=False,
            )
            data = json.loads(proc.stdout)
            self.assertEqual(data["metadata"]["native_abis"], ["arm64-v8a"])


if __name__ == "__main__":
    unittest.main()
