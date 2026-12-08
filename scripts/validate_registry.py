import sys
from pathlib import Path

from inti_core import load_registry


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    registry = load_registry(root)
    source_ids = [source.source_id for source in registry.sources]
    indicator_ids = [indicator.indicator_id for indicator in registry.indicators]
    if len(source_ids) != len(set(source_ids)) or len(indicator_ids) != len(set(indicator_ids)):
        print("Identificadores duplicados en el registro", file=sys.stderr)
        return 1
    print(f"Registro válido: {len(source_ids)} fuentes, {len(indicator_ids)} indicadores")
    return 0


if __name__ == "__main__":
    sys.exit(main())
