from datetime import UTC, datetime
from pathlib import Path

import httpx
from inti_core import load_registry

from inti_pipeline.storage import write_json


def check_sources(root: Path) -> list[dict[str, object]]:
    reports = []
    with httpx.Client(timeout=15, follow_redirects=False) as client:
        for source in load_registry(root).sources:
            report: dict[str, object] = {
                "source_id": source.source_id,
                "url": source.official_url,
                "checked_at": datetime.now(UTC).isoformat(),
            }
            try:
                with client.stream("GET", source.official_url) as response:
                    report.update(http_status=response.status_code, reachable=response.status_code < 400)
            except httpx.HTTPError as error:
                report.update(reachable=False, error=type(error).__name__)
            reports.append(report)
    write_json(root / "data/runs/source-check.json", reports)
    return reports
