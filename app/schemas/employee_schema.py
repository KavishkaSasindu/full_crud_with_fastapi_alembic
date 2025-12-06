from pydantic import BaseModel,EmailStr
from typing import Optional

class EmployeeBase(BaseModel):
    emp_firstname:str
    emp_middle_name:str
    emp_lastname:str
    emp_email:EmailStr
    emp_phone:Optional[str] = None
    
class EmployeeCreate(EmployeeBase):
    pass

class AllEmployee(EmployeeBase):
    emp_id:int
    
    class Config:
        from_attribute = True
        
class EmployeeUpdate(EmployeeBase):
    emp_firstname: Optional[str] = None
    emp_middle_name: Optional[str] = None
    emp_lastname: Optional[str] = None
    emp_email: Optional[str] = None
    emp_phone: Optional[str] = None