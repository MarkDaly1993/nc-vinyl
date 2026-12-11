from fastapi import FastAPI, Request
from db.seed import SEED_FUNCTION
from routes.get_user import router as user_router

app = FastAPI(title="NC Vinyl", debug=True)
app.include_router(user_router, prefix="/api")

def main():
    SEED_FUNCTION()

if __name__ == "__main__":
    main()