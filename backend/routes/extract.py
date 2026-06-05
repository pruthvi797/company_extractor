from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, HttpUrl
from sqlalchemy.orm import Session

from backend.core.extractor import extract
from backend.database.db import get_db
from backend.database.crud import save_extraction

router = APIRouter(prefix="/extract", tags=["Extraction"])


class ExtractRequest(BaseModel):
    url: str


class ExtractResponse(BaseModel):
    id:             int
    url:            str
    company_name:   str | None
    address:        str | None
    contact_number: str | None
    email_id:       str | None
    status:         str


@router.post("/", response_model=ExtractResponse)
def run_extraction(payload: ExtractRequest, db: Session = Depends(get_db)):
    """Extract company info from the given URL and persist the result."""
    url = payload.url.strip()
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    result = extract(url)

    if result.get("error"):
        raise HTTPException(status_code=422, detail=result["error"])

    record = save_extraction(db, url, result)
    return ExtractResponse(**record.to_dict())
