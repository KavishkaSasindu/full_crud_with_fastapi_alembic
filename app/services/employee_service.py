from sqlalchemy.orm import Session
from fastapi.params import Depends
from pydantic import EmailStr
from app.db.session import get_db
from typing import List
from fastapi import HTTPException,status
from app.schemas import employee_schema
from app.models.employee import Employee

#get employee by email
def get_employee_by_email(email: EmailStr, db: Session)->Employee:
    employee_data = db.query(Employee).filter(Employee.emp_email == email).first()
    return employee_data

# get all employee
def get_all_employee(db: Session = Depends(get_db))->List[type[Employee]]:
    return db.query(Employee).offset(0).all()

# create employee
def create_employee(data: employee_schema.EmployeeCreate, db: Session )->Employee:
    employee_data = Employee(**data.model_dump())
    db.add(employee_data)
    db.commit()
    db.refresh(employee_data)
    return employee_data

def get_employee_by_id(emp_id: int, db: Session)->Employee:
    exist_employee = db.query(Employee).filter(Employee.emp_id == emp_id).first() 
    return exist_employee

# update employee
def update_employee(emp_id: int, payload: employee_schema.EmployeeUpdate, db: Session)->Employee:
    exist_employee = get_employee_by_id(emp_id,db)
    if not exist_employee:
        return None
    
    update_data = payload.model_dump(exclude_unset=True)
    
    for key,value in update_data.items():
        setattr(exist_employee,key,value)
        
    db.commit()
    db.refresh(exist_employee)
    
    return exist_employee

# delete employee
def delete_employee(emp_id: int, db: Session):
    exist_employee = get_employee_by_id(emp_id,db)
    
    if not exist_employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No user found with this id"
        )
    
    db.delete(exist_employee)
    db.commit()

    return {f"delete the user with this {exist_employee.emp_email} email."}