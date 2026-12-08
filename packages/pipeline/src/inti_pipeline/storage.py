import hashlib
import json
import os
import tempfile
from pathlib import Path
from typing import Any


def digest(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def write_json(path: Path, value: Any) -> None:
    atomic_write(path, (json.dumps(value, ensure_ascii=False, indent=2, default=str) + "\n").encode())


def atomic_write(path: Path, content: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        handle.write(content)
        handle.flush()
        os.fsync(handle.fileno())
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def retain(root: Path, source_id: str, content: bytes, suffix: str) -> Path:
    path = root / "data/raw" / source_id / (digest(content) + suffix)
    if path.exists():
        if digest(path.read_bytes()) != digest(content):
            raise ValueError("Artefacto RAW alterado")
    else:
        atomic_write(path, content)
    return path
