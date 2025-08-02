from fastapi import FastAPI
from .database import Base, engine
from . import routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Receipt Processing API")
app.include_router(routes.router)

@app.get("/")
def root():
    return {"message": "Welcome to the Receipt Processing API! Go to /docs to use the API."}