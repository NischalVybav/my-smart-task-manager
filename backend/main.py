from contextlib import asynccontextmanager
from pathlib import Path
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI
from . import database
from .api import router

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


@asynccontextmanager
async def lifespan(app):
    database.init()
    yield

app = FastAPI(title= "My Smart Task Manager", lifespan= lifespan)
app.include_router(router)
app.mount("/static",StaticFiles(directory=FRONTEND), name = "static")


@app.get("/",include_in_schema=False)
def home():
    return FileResponse(FRONTEND / "index.html")


@app.get("/health")
def health():
    return {"status":"healthy"}

