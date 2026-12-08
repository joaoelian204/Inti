import os
from pathlib import Path


def find_root(root: Path | None = None) -> Path:
    if root is not None or os.getenv("INTI_ROOT"):
        candidate = Path(root or os.environ["INTI_ROOT"]).resolve()
        if not (candidate / "inti.toml").is_file():
            raise ValueError("INTI_ROOT debe apuntar a la raíz de Inti")
        return candidate
    for candidate in (Path.cwd(), *Path.cwd().parents):
        if (candidate / "inti.toml").is_file():
            return candidate
    raise ValueError("Ejecuta desde Inti o configura INTI_ROOT")
