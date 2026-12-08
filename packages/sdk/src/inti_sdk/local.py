from pathlib import Path

import duckdb
import polars as pl


def query_parquet(path: Path, columns: list[str] | None = None) -> pl.DataFrame:
    frame = pl.read_parquet(path)
    selected = columns or frame.columns
    if not set(selected) <= set(frame.columns):
        raise ValueError("Columnas desconocidas")
    with duckdb.connect(":memory:", config={"enable_external_access": False}) as connection:
        relation = connection.from_arrow(frame.select(selected).to_arrow())
        return relation.pl()
