from fastapi import APIRouter, UploadFile, File

from app.services.ocr_service import (
    detect_text_regions,
    extract_text_from_regions
)

router = APIRouter()

@router.post("/extract")
async def extract_from_image(file: UploadFile = File(...)):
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
        "text_detected": True,
        "regions_detected": len(regions),
        "extracted_text": text
    }
