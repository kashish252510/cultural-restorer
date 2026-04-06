from fastapi import FastAPI, File, UploadFile
from fastapi.staticfiles import StaticFiles
import shutil
import os
import cv2
import numpy as np

app = FastAPI()

# 📁 Create uploads folder if not exists
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ✅ Serve uploaded images
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")


# 🔥 Preprocessing Function
def preprocess_image(image_path):
    img = cv2.imread(image_path)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Remove noise
    denoised = cv2.GaussianBlur(gray, (5, 5), 0)

    # Adaptive threshold (better for documents)
    thresh = cv2.adaptiveThreshold(
        denoised,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        11,
        2
    )

    # Save processed image
    processed_path = image_path.replace(".", "_processed.")
    cv2.imwrite(processed_path, thresh)

    return processed_path


# 🚀 Upload API
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 🔥 Preprocess image
    processed_path = preprocess_image(file_path)

    return {
        "original": f"/uploads/{file.filename}",
        "processed": f"/uploads/{os.path.basename(processed_path)}",
        "message": "Upload + preprocessing done"
    }


# ✅ Optional: Root check
@app.get("/")
def home():
    return {"message": "Backend running 🚀"}