from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth", tags=["Auth"])

@auth_router.get("/")
async def hello_auth():
    return {"message": "Auth Hello World"}
