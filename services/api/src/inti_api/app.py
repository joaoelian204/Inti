import os
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from inti_core.project import find_root
from inti_pipeline.catalog_service import CatalogService

from inti_api.routes import create_router


def create_app(root: Path | None = None, public: bool | None = None) -> FastAPI:
    project = find_root(root)
    profile = os.getenv("INTI_PROFILE", "local")
    if profile not in {"local", "public"}:
        raise ValueError("INTI_PROFILE debe ser local o public")
    public = profile == "public" if public is None else public
    app = FastAPI(title="Inti", version="0.1.0", description="Educación superior y contexto laboral de Ecuador")
    app.state.catalog = CatalogService(project, public)

    @app.middleware("http")
    async def headers(request: Request, call_next):
        response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        if request.url.path.startswith("/v1"):
            response.headers["Cache-Control"] = "no-cache"
        return response

    @app.exception_handler(ValueError)
    async def integrity_error(request: Request, error: ValueError) -> JSONResponse:
        return JSONResponse(
            status_code=503, content={"detail": "Dataset no disponible: falló la verificación de integridad"}
        )

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "profile": "public" if public else "local"}

    app.include_router(create_router(app.state.catalog))
    docs = project / "site"
    if docs.exists():
        app.mount("/documentation", StaticFiles(directory=docs, html=True), name="documentation")
    frontend = project / "apps/explorer/dist"
    if frontend.exists():
        app.mount("/", StaticFiles(directory=frontend, html=True), name="explorer")
    return app


app = create_app()
