from fastapi import APIRouter, Depends, HTTPException, status
from ..auth.service import get_current_user
from ..auth.enums import Category

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

@router.get("/patient")
async def patient_dashboard(
    current_user = Depends(get_current_user)
):
    if current_user.category != Category.PATIENT:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Patient access only"
        )

    return {
        "message": "Patient dashboard (empty for now)"
    }

@router.get("/family")
async def family_dashboard(
    current_user = Depends(get_current_user)
):
    if current_user.category != Category.FAMILY:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Family access only"
        )

    return {
        "message": "Family dashboard (empty for now)"
    }
