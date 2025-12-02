import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .model_conroller import router
from .base_controller import router as base_router

def initialize() -> uvicorn.Server:
    app = FastAPI()
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(router=router, tags=[router.tag])
    app.include_router(router=base_router)
        
    config = uvicorn.Config(
        app,
        host="localhost",
        port=8080,
        loop="asyncio"
    )
    return uvicorn.Server(config)