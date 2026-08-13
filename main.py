
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import base64

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "AI Photo Editing App is running"}

@app.post("/generate")
async def generate(
    image: UploadFile = File(...),
    pose: str = Form("Original"),
    hair: str = Form("Original")
):
    image_data = await image.read()
    image_url = "data:" + image.content_type + ";base64," + base64.b64encode(image_data).decode()

    return {
        "status": "success",
        "image_url": image_url,
        "pose": pose,
        "hair": hair
    }
