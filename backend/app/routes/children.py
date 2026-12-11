from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.models.models import ChildRecord
from app.schemas.schemas import ChildCreate, ChildResponse, ChildUpdate
from app.services.auth import require_worker_auth

router = APIRouter(
    prefix="/api/children",
    tags=["Child Management"],
    dependencies=[Depends(require_worker_auth)],
)


@router.post("/", response_model=ChildResponse, status_code=status.HTTP_201_CREATED)
def register_child(payload: ChildCreate, db: Session = Depends(get_db)):
    """Register a child using a non-identifying label and worker-only growth fields."""
    existing = db.query(ChildRecord).filter(ChildRecord.child_code == payload.child_code).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Child code '{payload.child_code}' already exists.",
        )

    child = ChildRecord(**payload.model_dump())
    db.add(child)
    db.commit()
    db.refresh(child)
    return child


@router.get("/", response_model=List[ChildResponse])
def list_children(db: Session = Depends(get_db)):
    """View registered child records, excluding seeded demonstration records."""
    return (
        db.query(ChildRecord)
        .filter(ChildRecord.is_demo.is_(False))
        .order_by(ChildRecord.id.desc())
        .all()
    )


@router.get("/{child_id}", response_model=ChildResponse)
def get_child(child_id: int, db: Session = Depends(get_db)):
    """View a single child record by ID."""
    child = (
        db.query(ChildRecord)
        .filter(ChildRecord.id == child_id, ChildRecord.is_demo.is_(False))
        .first()
    )
    if not child:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Child record not found.")
    return child


@router.put("/{child_id}", response_model=ChildResponse)
def update_child(child_id: int, payload: ChildUpdate, db: Session = Depends(get_db)):
    """Update child information and basic growth-monitoring measurements."""
    child = (
        db.query(ChildRecord)
        .filter(ChildRecord.id == child_id, ChildRecord.is_demo.is_(False))
        .first()
    )
    if not child:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Child record not found.")

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(child, field, value)

    db.commit()
    db.refresh(child)
    return child
