import fcntl
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def pipeline_lock(root: Path):
    path = root / "data/runs/pipeline.lock"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            raise ValueError("Ya existe una ejecución de pipeline activa") from error
        try:
            yield
        finally:
            fcntl.flock(lock, fcntl.LOCK_UN)
