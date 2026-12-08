import time
from urllib.parse import urljoin, urlparse

import httpx

ALLOWED_HOSTS = frozenset(
    {
        "www.datosabiertos.gob.ec",
        "www.ecuadorencifras.gob.ec",
        "cloud-pro.senescyt.gob.ec",
        "webhistorico.epn.edu.ec",
        "www.epn.edu.ec",
        "creativecommons.org",
    }
)


class OfficialClient:
    def __init__(self, max_bytes: int = 80_000_000) -> None:
        self.max_bytes = max_bytes

    def get(self, url: str) -> bytes:
        for attempt in range(3):
            try:
                return self._get(url)
            except (httpx.TimeoutException, httpx.NetworkError):
                if attempt == 2:
                    raise
                time.sleep(attempt + 1)
        raise RuntimeError("Descarga agotada")

    def _get(self, url: str) -> bytes:
        with httpx.Client(timeout=40, headers={"User-Agent": "Inti/0.1 (public research catalog)"}) as client:
            for _ in range(5):
                parsed = urlparse(url)
                if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS or parsed.port not in (None, 443):
                    raise ValueError("URL fuera de la lista de fuentes oficiales HTTPS")
                with client.stream("GET", url) as response:
                    if response.is_redirect:
                        url = urljoin(url, response.headers["location"])
                        continue
                    response.raise_for_status()
                    chunks = bytearray()
                    for chunk in response.iter_bytes():
                        chunks.extend(chunk)
                        if len(chunks) > self.max_bytes:
                            raise ValueError("Recurso supera el límite de descarga")
                    if not chunks:
                        raise ValueError("Recurso vacío")
                    return bytes(chunks)
        raise ValueError("Demasiadas redirecciones")
