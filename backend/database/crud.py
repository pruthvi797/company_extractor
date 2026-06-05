from sqlalchemy.orm import Session
from backend.database.models import Extraction


def save_extraction(db: Session, url: str, result: dict) -> Extraction:
    """Persist an extraction result to the database."""
    found = sum(1 for v in [result.get("company_name"), result.get("address"),
                             result.get("contact_number"), result.get("email_id")] if v)
    if found == 0:
        status = "failed"
    elif found < 4:
        status = "partial"
    else:
        status = "success"

    record = Extraction(
        url            = url,
        company_name   = result.get("company_name"),
        address        = result.get("address"),
        contact_number = result.get("contact_number"),
        email_id       = result.get("email_id"),
        status         = status,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_all_extractions(db: Session, limit: int = 50) -> list[Extraction]:
    """Fetch recent extractions, newest first."""
    return db.query(Extraction).order_by(Extraction.created_at.desc()).limit(limit).all()


def get_extraction_by_id(db: Session, extraction_id: int) -> Extraction | None:
    return db.query(Extraction).filter(Extraction.id == extraction_id).first()


def delete_extraction(db: Session, extraction_id: int) -> bool:
    record = get_extraction_by_id(db, extraction_id)
    if not record:
        return False
    db.delete(record)
    db.commit()
    return True
