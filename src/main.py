from fastapi import FastAPI
# Імпорт твого нового роутера
from src.external_api import router as external_router

app = FastAPI()

# Підключення роутера
app.include_router(external_router.router)

@app.get("/")
def root():
    return {"message": "Hello from FastAPI"}