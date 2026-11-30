from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import os

from qr_generator import generate_qr

app = FastAPI(title="QR Studio API")

# Allow frontend to communicate with backend
frontend_url = os.getenv("FRONTEND_URL")

allowed_origins = ["http://localhost:5173"]

if frontend_url:
    allowed_origins.append(frontend_url)

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QRRequest(BaseModel):
    url: str

@app.get("/")
def home():
    return {"message": "QR Studio Backend Running"}

@app.post("/generate-qr")
def create_qr(request: QRRequest):

    qr_image = generate_qr(request.url)

    return StreamingResponse(
        qr_image,
        media_type="image/png"
    )