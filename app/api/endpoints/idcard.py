from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from app.repositories.idcard import  extract_idcard_info

router = APIRouter(prefix="/idcard_extractor", tags=["idcard_extractor"])

@router.post("/idcard-info")
async def read_idcard_infos(file: UploadFile = File(...)):
    content = await file.read()
    idcard_info =  await extract_idcard_info(content)

    if not idcard_info:
        raise HTTPException(status_code=400, detail="Failed to extract ID card information")
    
    return idcard_info