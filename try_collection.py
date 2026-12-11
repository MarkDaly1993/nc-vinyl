import uvicorn
from fastapi import FastAPI
from routes.get_collection import collection_router as router

app = FastAPI()
app.include_router(router)

uvicorn.run(app, port=8000)