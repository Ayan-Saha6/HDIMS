from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from uuid import UUID
from app.database import get_db
from app.models.user import User, RoleEnum
from app.models.patient import Patient
from app.models.medical import MedicalHistory, Medication, Vaccination
from app.schemas.patient import (
    PatientProfileUpdate, PatientOut,
    MedicalHistoryCreate, MedicalHistoryOut,
    MedicationCreate, MedicationOut,
    VaccinationCreate, VaccinationOut
)
from app.services.auth_service import get_current_user, require_roles

router = APIRouter(prefix="/api/patients", tags=["Patients"])

@router.get("/me/profile", response_model=PatientOut)
def get_my_profile(db: Session = Depends(get_db), current_user: User = Depends(require_roles(RoleEnum.patient))):
    profile = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(404, "Patient profile not found")
    return profile

@router.put("/me/profile", response_model=PatientOut)
def update_my_profile(data: PatientProfileUpdate, db: Session = Depends(get_db), current_user: User = Depends(require_roles(RoleEnum.patient))):
    profile = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(404, "Profile not found")
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(profile, key, value)
    db.commit()
    db.refresh(profile)
    return profile

# Medical History
@router.get("/me/history", response_model=List[MedicalHistoryOut])
def get_my_history(db: Session = Depends(get_db), current_user: User = Depends(require_roles(RoleEnum.patient))):
    profile = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    return db.query(MedicalHistory).filter(MedicalHistory.patient_id == profile.id).all()

@router.post("/me/history", response_model=MedicalHistoryOut, status_code=201)
def add_history(data: MedicalHistoryCreate, db: Session = Depends(get_db), current_user: User = Depends(require_roles(RoleEnum.patient))):
    profile = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    entry = MedicalHistory(patient_id=profile.id, **data.model_dump())
    db.add(entry); db.commit(); db.refresh(entry)
    return entry

# Medications
@router.get("/me/medications", response_model=List[MedicationOut])
def get_medications(db: Session = Depends(get_db), current_user: User = Depends(require_roles(RoleEnum.patient))):
    profile = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    return db.query(Medication).filter(Medication.patient_id == profile.id).all()

@router.post("/me/medications", response_model=MedicationOut, status_code=201)
def add_medication(data: MedicationCreate, db: Session = Depends(get_db), current_user: User = Depends(require_roles(RoleEnum.patient))):
    profile = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    med = Medication(patient_id=profile.id, **data.model_dump())
    db.add(med); db.commit(); db.refresh(med)
    return med

# Vaccinations
@router.get("/me/vaccinations", response_model=List[VaccinationOut])
def get_vaccinations(db: Session = Depends(get_db), current_user: User = Depends(require_roles(RoleEnum.patient))):
    profile = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    return db.query(Vaccination).filter(Vaccination.patient_id == profile.id).all()

@router.post("/me/vaccinations", response_model=VaccinationOut, status_code=201)
def add_vaccination(data: VaccinationCreate, db: Session = Depends(get_db), current_user: User = Depends(require_roles(RoleEnum.patient))):
    profile = db.query(Patient).filter(Patient.user_id == current_user.id).first()
    vax = Vaccination(patient_id=profile.id, **data.model_dump())
    db.add(vax); db.commit(); db.refresh(vax)
    return vax