from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from datetime import datetime
from app.models.report import ReportTypeEnum, ReportStatusEnum

class ReportOut(BaseModel):
    id: UUID
    patient_id: UUID
    report_type: ReportTypeEnum
    report_date: datetime
    title: str
    description: Optional[str]
    file_name: Optional[str]
    file_size: Optional[str]
    status: ReportStatusEnum
    ai_summary: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True