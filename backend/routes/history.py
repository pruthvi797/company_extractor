from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.db import get_db
from backend.database.crud import get_all_extractions, get_extraction_by_id, delete_extraction

router = APIRouter(prefix="/history", tags=["History"])


@router.get("/")
def list_history(limit: int = 50, db: Session = Depends(get_db)):
    """Return recent extractions, newest first."""
    records = get_all_extractions(db, limit=limit)
    return [r.to_dict() for r in records]


@router.get("/{extraction_id}")
def get_history_item(extraction_id: int, db: Session = Depends(get_db)):
    record = get_extraction_by_id(db, extraction_id)
    if not record:
        raise HTTPException(status_code=404, detail="Extraction not found")
    return record.to_dict()


@router.delete("/{extraction_id}")
def delete_history_item(extraction_id: int, db: Session = Depends(get_db)):
    deleted = delete_extraction(db, extraction_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Extraction not found")
    return {"message": f"Extraction {extraction_id} deleted"}
