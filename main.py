from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from db.seed import  seed
from routes.get_user import router as user_router
from routes.get_barcode import barcode_router
from routes.get_collection import collection_router
from routes.post_collection import post_collection_router
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.encoders import jsonable_encoder
from redis_fastapi import FastAPIRedis, AsyncRedisDep

app = FastAPI(title="NC Vinyl", debug=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

FastAPIRedis
app.include_router(user_router, prefix="/api")
app.include_router(barcode_router)
app.include_router(collection_router, prefix="/api")
app.include_router(post_collection_router, prefix="/api")
app.include_router(cache_lookup_router, prefix="/api")



@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exc:RequestValidationError):
    return JSONResponse(
        status_code=400,
        content = jsonable_encoder({'code': '400', 'message': 'Invalid Entry'})
    )

def main():
    seed()

if __name__ == "__main__":
    main()