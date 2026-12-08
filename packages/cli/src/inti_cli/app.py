import argparse
import json
import sys
from pathlib import Path

from inti_core import load_registry
from inti_core.project import find_root
from inti_pipeline.catalog_service import CatalogService
from inti_pipeline.checks import check_sources
from inti_pipeline.definitions import OFFER_ID, REESS_ID
from inti_pipeline.reporting import update_readme
from inti_pipeline.runner import run_source


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(prog="inti", description="Catálogo y pipeline verificable de Inti")
    result.add_argument("--root", type=Path)
    commands = result.add_subparsers(dest="command", required=True)
    for name, action in (("sources", "validate"), ("catalog", "show"), ("indicators", "validate")):
        child = commands.add_parser(name)
        child.add_argument("action", nargs="?", default=action, choices=[action])
    pipeline = commands.add_parser("pipeline")
    pipeline.add_argument("action", choices=["run"])
    pipeline.add_argument("--source", choices=[OFFER_ID, REESS_ID, "all"], default="all")
    pipeline.add_argument("--offline", action="store_true")
    commands.add_parser("check-sources")
    commands.add_parser("report")
    server = commands.add_parser("serve")
    server.add_argument("--port", type=int, default=8010)
    return result


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    try:
        root = find_root(args.root)
        if args.command == "pipeline":
            targets = [OFFER_ID, REESS_ID] if args.source == "all" else [args.source]
            reports = [run_source(root, source, args.offline) for source in targets]
            print(json.dumps(reports, ensure_ascii=False, indent=2))
            update_readme(root)
            return int(any(report["status"] == "failed" for report in reports))
        if args.command == "serve":
            import os

            import uvicorn

            os.environ["INTI_ROOT"] = str(root)
            uvicorn.run("inti_api.app:create_app", factory=True, host="127.0.0.1", port=args.port)
            return 0
        if args.command == "report":
            print(update_readme(root))
            return 0
        if args.command == "check-sources":
            reports = check_sources(root)
            print(json.dumps(reports, ensure_ascii=False, indent=2))
            return int(any(not report["reachable"] for report in reports))
        registry = load_registry(root)
        if args.command in {"sources", "indicators"}:
            print(f"Registro válido: {len(registry.sources)} fuentes, {len(registry.indicators)} fichas propuestas")
        else:
            print(json.dumps(CatalogService(root).datasets(), ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError, KeyError) as error:
        print(str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
