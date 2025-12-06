from fastapi import FastAPI
from app.controller.employee_router import router as employee_router

app = FastAPI(title="Employee API")
app.include_router(employee_router)

