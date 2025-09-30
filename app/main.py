from fastapi import FastAPI
from app.routes import router

app = FastAPI()

# Incluir rutas
app.include_router(router)
