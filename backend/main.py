from fastapi import FastAPI
from .database import Base,engine
from .api import router
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Memory Mate 2.0",description="Ki ar description debo bol bhai",version="0.1")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

@app.get("/")
async def landing_page():
    return {
        "message": "Welcome to MemoryMate API",
        "docs": "/docs",
        "version": "v1"
    }