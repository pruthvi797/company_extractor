from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from backend.database.db import Base


class Extraction(Base):
    __tablename__ = "extractions"

    id             = Column(Integer, primary_key=True, index=True)
    url            = Column(String, nullable=False)
    company_name   = Column(String, nullable=True)
    address        = Column(String, nullable=True)
    contact_number = Column(String, nullable=True)
    email_id       = Column(String, nullable=True)
    status         = Column(String, default="success")   # success | partial | failed
    created_at     = Column(DateTime(timezone=True), server_default=func.now())

    def to_dict(self):
        return {
            "id":             self.id,
            "url":            self.url,
            "company_name":   self.company_name,
            "address":        self.address,
            "contact_number": self.contact_number,
            "email_id":       self.email_id,
            "status":         self.status,
            "created_at":     str(self.created_at),
        }
