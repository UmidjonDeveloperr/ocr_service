from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.endpoints import idcard


app = FastAPI(
    title="OCR API",
    description="API for ocr user ID cards",
    version="1.0.0",
    lifespan=None,
    # docs_url=None,
    # redoc_url=None,
    # openapi_url=None
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["authorization", "x-refresh-token"]
)

app.include_router(idcard.router)


@app.get("/")
async def root():
    return {"message": "Hello World"}