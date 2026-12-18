from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from db.seed import  seed
from exceptions import AddressNotFoundError
from routes.get_user import router as user_router
from routes.get_barcode import barcode_router
from routes.get_collection import collection_router
from routes.post_collection import post_collection_router
from routes.get_map_data import map_router
from routes.get_feed import feed_router
from routes.auth_login import login_router
from routes.auth_register import register_router
from routes.get_me import auth_user_router
from routes.get_record import record_router
from routes.patch_is_public import privacy_router
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.encoders import jsonable_encoder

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
app.include_router(post_collection_router, prefix="/api")
app.include_router(feed_router, prefix="/api")
app.include_router(login_router, prefix="/api")
app.include_router(register_router, prefix="/api")
app.include_router(auth_user_router, prefix="/api")
app.include_router(map_router,prefix="/api")
app.include_router(record_router,prefix="/api")
app.include_router(privacy_router, prefix="/api")




@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exc:RequestValidationError):
    return JSONResponse(
        status_code=400,
        content = jsonable_encoder({'code': '400', 'message': 'Invalid Entry'})
    )

@app.exception_handler(AddressNotFoundError)
def address_exception_handler(request: Request, exc:AddressNotFoundError):
    return JSONResponse(
        status_code=exc.code,
        content=jsonable_encoder({'code': exc.code, 'message': exc.message})
    )


def main():
    seed()

if __name__ == "__main__":
    main()