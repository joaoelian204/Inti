import ast
import sys
from pathlib import Path

CORE = Path(__file__).resolve().parents[2] / "packages" / "core" / "src" / "inti_core"


def _imports(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name.split(".")[0] for alias in node.names)
        if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            names.add(node.module.split(".")[0])
    return names


def test_core_uses_stdlib_or_itself() -> None:
    allowed = set(sys.stdlib_module_names) | {"__future__", "inti_core"}
    for path in CORE.rglob("*.py"):
        assert _imports(path) <= allowed, path


def test_core_has_no_runtime_dependencies() -> None:
    data = (CORE.parents[1] / "pyproject.toml").read_text(encoding="utf-8")
    assert "dependencies = []" in data
