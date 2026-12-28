# Creamos el primer router

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from ..database import get_db
from  .. import models, schemas, auth

# Creamos el router.
router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

# Endpoint 1 — Registro (POST /register). (Esta parte es importante).
@router.post("/register", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
# Recibe
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()
    # Verifica
    if existing_user:
        raise HTTPException(status_code=400, detail="El correo ya está registrado")

    # Si está disponible lo creamos. 
    new_user = models.User(
        name = user.name,
        email = user.email,
        # Crea el usuario usando auth.hash_password(user.password)
        password_hash = auth.hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# Endpoint 2 — Registro (POST /register). (Esta parte es importante).
@router.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session =Depends(get_db)):
    user = db.query(models.User).filter(
        models.User.email == form_data.username
    ).first()

    if not user or not auth.verify_password(form_data.password, str(user.password_hash)):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contraseña incorrecta"
        )

    access_token = auth.create_access_token(
        data={"sub": str(user.id)}
        )
    return {"access_token": access_token, "token_type": "bearer"}

