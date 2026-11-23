"""One uv virtualenv per (project, python). Shared by all bugs of that project."""
from __future__ import annotations

import subprocess
from pathlib import Path

from config import BASE_PACKAGES, PROJECT_PACKAGES, UV, WORK


def env_python(project: str, py: str) -> Path:
    venv = WORK / "envs" / f"{project}-py{py}"
    python = venv / "bin" / "python"
    marker = venv / ".ready"
    wanted = " ".join(BASE_PACKAGES + PROJECT_PACKAGES.get(project, []))
    if marker.exists() and marker.read_text() == wanted:
        return python
    venv.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([str(UV), "venv", "--quiet", "--clear", "--python", py, str(venv)], check=True)
    subprocess.run([str(UV), "pip", "install", "--quiet", "--python", str(python), *wanted.split()], check=True)
    marker.write_text(wanted)
    return python
