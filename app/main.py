from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.upload import router as upload_router
from app.api.routes.ask import router as ask_router
from app.api.routes.health import router as health_router


app = FastAPI(
    title="Industrial Maintenance Copilot"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


app.include_router(upload_router)
app.include_router(ask_router)
app.include_router(health_router)


@app.get("/")
async def root():

    return {
        "message": "Industrial Maintenance Copilot API"
    }