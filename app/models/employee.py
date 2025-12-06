from sqlalchemy import Column,Integer,String
from app.db.session import Base

class Employee(Base):
    __tablename__ = "employees"

    emp_id = Column(Integer, primary_key=True, index=True)
    emp_firstname = Column(String(30),nullable=False)
    emp_middle_name = Column(String(30),nullable=False)
    emp_lastname = Column(String(30),nullable=False)
    emp_email = Column(String(50), unique=True, nullable=False)
    emp_phone = Column(String(30),nullable=True)