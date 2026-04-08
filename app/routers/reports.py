import os
import uuid
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List, Optional
from uuid import UUID
from datetime import datetime
from app.database import get_db
from app.models.user import User, RoleEnum
from app.models.patient import Patient
from app.models.report import Report, ReportTypeEnum, ReportStatusEnum
from app.schemas.report import ReportOut
from app.services.auth_service import get_current_user, require_roles

router = APIRouter(prefix="/api/reports", tags=["Reports"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload", response_model=ReportOut, status_code=201)
async def upload_report(
    patient_id: str = Form(...),
    report_type: ReportTypeEnum = Form(...),
    report_date: str = Form(...),
    title: str = Form(...),
    description: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(404, "Patient not found")

    file_path = None
    file_name = None
    file_size = None
    if file and file.filename:
        ext = file.filename.split(".")[-1]
        saved_name = f"{uuid.uuid4()}.{ext}"
        file_path = os.path.join(UPLOAD_DIR, saved_name)
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        file_name = file.filename
        file_size = f"{len(content) / 1024:.1f} KB"

    report = Report(
        patient_id=patient_id,
        uploaded_by=current_user.id,
        report_type=report_type,
        report_date=datetime.fromisoformat(report_date),
        title=title,
        description=description,
        file_path=file_path,
        file_name=file_name,
        file_size=file_size,
    )
    db.add(report); db.commit(); db.refresh(report)
    return report

@router.get("/my", response_model=List[ReportOut])
def get_my_reports(db: Session = Depends(get_db), current_user: User = Depends(require_roles(RoleEnum.patient))):
    patient = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    if not patient:
        raise HTTPException(404, "Patient profile not found")
    return db.query(Report).filter(Report.patient_id == patient.id).order_by(Report.report_date.desc()).all()

@router.get("/patient/{patient_id}", response_model=List[ReportOut])
def get_patient_reports(
    patient_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(RoleEnum.doctor, RoleEnum.super_admin))
):
    return db.query(Report).filter(Report.patient_id == patient_id).order_by(Report.report_date.desc()).all()