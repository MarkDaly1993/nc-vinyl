from fastapi import FastAPI, Request
from db.seed import  seed
from routes.get_user import router as user_router
from routes.get_barcode import barcode_router
from routes.get_collection import collection_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="NC Vinyl", debug=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(user_router, prefix="/api")
app.include_router(barcode_router)
app.include_router(collection_router, prefix="/api")


def main():
    seed()

if __name__ == "__main__":
    main()