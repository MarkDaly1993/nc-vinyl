from fastapi import FastAPI, Request
from db.seed import seed
from routes.get_user import router as user_router
from routes.get_collection import collection_router

app = FastAPI(title="NC Vinyl", debug=True)
app.include_router(user_router, prefix="/api")
app.include_router(collection_router, prefix="/api")

def main():
    seed()

if __name__ == "__main__":
    main()