from app.db.session import get_db
from sqlalchemy.orm import Session
from fastapi.params import Depends
from typing import List
from app.schemas import employee_schema
from app.services import employee_service
from fastapi import APIRouter,HTTPException,status

router = APIRouter(prefix="/employee", tags=["employees"])

@router.get("/",response_model=List[employee_schema.AllEmployee], status_code=status.HTTP_200_OK)
def get_allEmployee(db: Session = Depends(get_db)):
    all_employee_data = employee_service.get_all_employee(db)
    return all_employee_data

@router.post("/",response_model=employee_schema.AllEmployee, status_code=status.HTTP_201_CREATED)
def create_employee(employee_req: employee_schema.EmployeeCreate, db: Session = Depends(get_db)):
    exist_employee = employee_service.get_employee_by_email(employee_req.emp_email,db)
    if exist_employee:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This email is already in the database"
        )
    created_employee = employee_service.create_employee(employee_req,db)
    return created_employee

@router.put("/{id}",response_model=employee_schema.AllEmployee, status_code=status.HTTP_200_OK)
def update_employee(id: int, employee_req: employee_schema.EmployeeUpdate, db: Session = Depends(get_db)):
    updated_employee = employee_service.update_employee(id,employee_req,db)
    
    if not updated_employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found with this ID"
        )
    return updated_employee

@router.delete("/{id}")
def delete_employee(id: int, db: Session = Depends(get_db)):
    delete_employee = employee_service.delete_employee(id,db)
    
    if not delete_employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No user found with this id"
        )
    return delete_employee