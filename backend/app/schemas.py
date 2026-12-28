# schemas.py
# schemas.py es el validador de datos. Es como una aduana. 

from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date

# Usuarios.
# Entrada al registrarse.
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

# Salida al responder.
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    model_config = {"from_attributes": True}

class Token(BaseModel):
    access_token: str
    token_type: str


# Gastos.
# Entrada al registrarse.
class ExpenseCreate(BaseModel):
    monto: float
    categoria: str
    descripcion: Optional[str] = None
    fecha: date

# Salida al responder.
class ExpenseResponse(BaseModel):
    id: int
    user_id: int
    monto: float
    categoria: str
    descripcion: Optional[str] = None
    fecha: date
    model_config = {"from_attributes": True}