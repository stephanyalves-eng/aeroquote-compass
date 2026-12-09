import os
import tempfile
from pathlib import Path

BASE_URL = os.environ.get("AEROQUOTE_BASE_URL", "http://127.0.0.1:8080").rstrip("/")
ARTIFACT_ROOT = Path(
    os.environ.get(
        "AEROQUOTE_BROWSER_ARTIFACTS",
        str(Path(tempfile.gettempdir()) / "aeroquote-compass-browser"),
    )
)


def artifact_dir(name: str) -> Path:
    directory = ARTIFACT_ROOT / name
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def artifact_path(name: str) -> Path:
    path = ARTIFACT_ROOT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    return path
