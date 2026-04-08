from pydantic import BaseModel
from typing import Optional, List
from uuid import UUID
from datetime import datetime, date
from app.models.patient import GenderEnum, BloodGroupEnum

class PatientProfileUpdate(BaseModel):
    date_of_birth: Optional[date] = None
    gender: Optional[GenderEnum] = None
    blood_group: Optional[BloodGroupEnum] = None
    address: Optional[str] = None
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None
    allergies: Optional[str] = None
    chronic_conditions: Optional[str] = None

class PatientOut(BaseModel):
    id: UUID
    user_id: UUID
    date_of_birth: Optional[date]
    gender: Optional[GenderEnum]
    blood_group: Optional[BloodGroupEnum]
    address: Optional[str]
    allergies: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True

class MedicalHistoryCreate(BaseModel):
    condition: str
    diagnosed_date: Optional[date] = None
    notes: Optional[str] = None

class MedicalHistoryOut(BaseModel):
    id: UUID
    condition: str
    diagnosed_date: Optional[date]
    notes: Optional[str]
    created_at: datetime
    class Config:
        from_attributes = True

class MedicationCreate(BaseModel):
    name: str
    dosage: Optional[str] = None
    frequency: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    prescribed_by: Optional[str] = None
    notes: Optional[str] = None

class MedicationOut(BaseModel):
    id: UUID
    name: str
    dosage: Optional[str]
    frequency: Optional[str]
    start_date: Optional[date]
    end_date: Optional[date]
    notes: Optional[str]
    created_at: datetime
    class Config:
        from_attributes = True

class VaccinationCreate(BaseModel):
    vaccine_name: str
    date_administered: date
    dose_number: Optional[str] = None
    next_due_date: Optional[date] = None

class VaccinationOut(BaseModel):
    id: UUID
    vaccine_name: str
    date_administered: date
    dose_number: Optional[str]
    next_due_date: Optional[date]
    created_at: datetime
    class Config:
        from_attributes = True