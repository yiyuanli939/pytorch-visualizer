"""FastAPI backend for PyTorch Tutor."""

import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.execute import router as execute_router
from app.routes.examples import router as examples_router
from app.routes.tutorials import router as tutorials_router
from app.routes.catalog import router as catalog_router

app = FastAPI(
    title="PyTorch Tutor API",
    version="0.1.0",
    description="Backend API for PyTorch code execution and trace generation",
)

default_origins = [
    "http://localhost:5173",
    "http://localhost:4173",
]
allow_origins = [
    origin.strip()
    for origin in os.getenv("ALLOWED_ORIGINS", ",".join(default_origins)).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(execute_router, prefix="/execute", tags=["execute"])
app.include_router(examples_router, prefix="/examples", tags=["examples"])
app.include_router(tutorials_router, prefix="/tutorials", tags=["tutorials"])
app.include_router(catalog_router, prefix="/catalog", tags=["catalog"])


@app.get("/health")
async def health():
    return {"status": "ok"}
