# Creamos el main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routers import auth, expenses

Base.metadata.create_all(bind=engine)

app = FastAPI(title="GastoFlash API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Conectamos los routers.
app.include_router(auth.router)
app.include_router(expenses.router)

@app.get("/")
def status():
    return {
        "status": "ok",
        "message": "GastoFlash API corriendo"
    }