from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID
from app.database import get_db
from app.models.user import User, RoleEnum
from app.models.patient import Patient
from app.models.doctor import Doctor
from app.models.report import Report
from app.services.auth_service import require_roles

router = APIRouter(prefix="/api/admin", tags=["Admin"])

@router.get("/stats")
def get_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(RoleEnum.super_admin))
):
    return {
        "total_users": db.query(User).count(),
        "total_patients": db.query(User).filter(User.role == RoleEnum.patient).count(),
        "total_doctors": db.query(User).filter(User.role == RoleEnum.doctor).count(),
        "total_reports": db.query(Report).count(),
        "active_users": db.query(User).filter(User.is_active == True).count(),
    }

@router.get("/users", response_model=List[dict])
def list_all_users(
    skip: int = 0, limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(RoleEnum.super_admin))
):
    users = db.query(User).offset(skip).limit(limit).all()
    return [{"id": str(u.id), "email": u.email, "full_name": u.full_name, "role": u.role, "is_active": u.is_active, "created_at": u.created_at.isoformat()} for u in users]

@router.put("/users/{user_id}/toggle-active")
def toggle_user(
    user_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles(RoleEnum.super_admin))
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(404, "User not found")
    user.is_active = not user.is_active
    db.commit()
    return {"id": str(user.id), "is_active": user.is_active}

@router.get("/doctors", response_model=List[dict])
def list_doctors(db: Session = Depends(get_db), current_user: User = Depends(require_roles(RoleEnum.super_admin, RoleEnum.patient))):
    doctors = db.query(User).filter(User.role == RoleEnum.doctor, User.is_active == True).all()
    result = []
    for d in doctors:
        prof = d.doctor_profile
        result.append({
            "id": str(d.id),
            "doctor_profile_id": str(prof.id) if prof else None,
            "full_name": d.full_name,
            "email": d.email,
            "specialization": prof.specialization if prof else None,
        })
    return result