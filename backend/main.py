from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from contextlib import asynccontextmanager

from backend.infrastructure.adapter import RandomUserAPIAdapter
from backend.application.service import GeneratePersonsService
from backend.presentation.controller import router
from backend.presentation.dtos import HealthDTO
import backend.presentation.controller as controller
from backend.config import Config
from backend.messages import Messages


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Inicializa el servicio"""
    adapter = RandomUserAPIAdapter()
    service = GeneratePersonsService(generator_port=adapter)
    controller._service = service
    print(Messages.INIT_SUCCESS)
    yield
    print(Messages.INIT_CLOSING)


app = FastAPI(
    title=Config.APP_NAME,
    description=Config.APP_DESCRIPTION,
    version=Config.APP_VERSION,
    lifespan=lifespan
)

app.mount("/static", StaticFiles(directory="frontend"), name="static")
app.include_router(router)


@app.get("/")
async def root():
    return FileResponse("frontend/index.html")


@app.get("/api/health", response_model=HealthDTO, tags=["Health"])
async def health():
    return HealthDTO(status=Messages.HEALTH_STATUS, service=Config.APP_NAME, version=Config.APP_VERSION)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "backend.main:app",
        host=Config.SERVER_HOST,
        port=Config.SERVER_PORT,
        reload=Config.SERVER_RELOAD
    )
