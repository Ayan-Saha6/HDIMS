import uuid
import datetime
import enum
from sqlalchemy import Column, String, ForeignKey, DateTime, Text, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database import Base

class ReportTypeEnum(str, enum.Enum):
    blood_test = "blood_test"
    urine_test = "urine_test"
    xray = "xray"
    mri = "mri"
    ct_scan = "ct_scan"
    ecg = "ecg"
    ultrasound = "ultrasound"
    biopsy = "biopsy"
    other = "other"

class ReportStatusEnum(str, enum.Enum):
    uploaded = "uploaded"
    processing = "processing"
    ready = "ready"

class Report(Base):
    __tablename__ = "reports"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = Column(UUID(as_uuid=True), ForeignKey("patients.id"), nullable=False)
    uploaded_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    report_type = Column(Enum(ReportTypeEnum), nullable=False)
    report_date = Column(DateTime, nullable=False)
    title = Column(String(500), nullable=False)
    description = Column(Text, nullable=True)
    file_path = Column(String(1000), nullable=True)
    file_name = Column(String(500), nullable=True)
    file_size = Column(String(50), nullable=True)
    status = Column(Enum(ReportStatusEnum), default=ReportStatusEnum.uploaded)
    extracted_text = Column(Text, nullable=True)
    ai_summary = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    patient = relationship("Patient", back_populates="reports")