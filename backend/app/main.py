from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, UploadFile, File, HTTPException
from app.api.routes import router
from app.services.ocr_service import detect_text_regions

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/extract")
async def extract_from_image(file: UploadFile = File(...)):
    try:
        image_bytes = await file.read()

        regions = detect_text_regions(image_bytes)

        if not regions:
            return {
                "text_detected": False,
                "regions_detected": 0,
                "extracted_text": ""
            }
            
        text = extract_text_from_regions(regions)

        return {
            "text_detected": bool(text.strip()),
            "regions_detected": len(regions),
            "extracted_text": text
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
