"""
Download the last published PohLang Windows SDK and install the runtime binary.
PohLang is paused and pre-alpha. The last published binaries are the historical v0.6.6 release.
"""
import datetime
import io
import json
import subprocess
import zipfile
from pathlib import Path
from urllib.request import Request, urlopen

RELEASE_URL = "https://github.com/pohlang/Pohlang/releases/download/v0.6.6/pohlang-sdk-v0.6.6-windows-x64.zip"


def download_official_release():
    plhub_root = Path(__file__).parent
    runtime_dir = plhub_root / "Runtime" / "bin"
    runtime_dir.mkdir(parents=True, exist_ok=True)

    print("Downloading the last published PohLang Windows SDK (v0.6.6)...")
    print(f"URL: {RELEASE_URL}")
    print("PohLang source is now 0.0.1 pre-alpha and paused. This binary may still report 0.6.6.")

    req = Request(RELEASE_URL, headers={"User-Agent": "PLHub-Installer"})
    with urlopen(req, timeout=60) as response:
        zip_data = response.read()

    exe_path = runtime_dir / "pohlang.exe"
    with zipfile.ZipFile(io.BytesIO(zip_data)) as zf:
        member = next((name for name in zf.namelist() if name.replace("\\", "/").endswith("pohlang.exe")), None)
        if member is None:
            print("Error: pohlang.exe not found in archive")
            return 1
        exe_path.write_bytes(zf.read(member))
        print(f"Extracted {member} to {exe_path}")

    metadata = {
        "pohlang_version": "0.6.6",
        "source_repo": "https://github.com/pohlang/Pohlang",
        "build_profile": "release",
        "installed_at": datetime.datetime.now().isoformat(),
        "source": "official_release",
        "release_url": RELEASE_URL,
        "project_status": "paused-pre-alpha",
    }
    metadata_path = plhub_root / "Runtime" / "pohlang_metadata.json"
    metadata_path.write_text(json.dumps(metadata, indent=2))

    result = subprocess.run([str(exe_path), "--version"], capture_output=True, text=True)
    if result.returncode == 0:
        print(result.stdout.strip() or "Runtime responded.")
    else:
        print("Runtime was installed, but --version failed on this machine.")
    return 0


if __name__ == "__main__":
    raise SystemExit(download_official_release())
