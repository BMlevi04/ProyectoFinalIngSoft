from fastapi import APIRouter, HTTPException
from passlib.context import CryptContext
from app.models import UserRegister, UserLogin
from app.database import get_user_by_email, create_user
from app.auth import create_access_token

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.post("/auth/register")
def register(user: UserRegister):
    if get_user_by_email(user.email):
        raise HTTPException(status_code=400, detail="Usuario ya existe")
    
    # Hashear contraseña directamente
    hashed_password = pwd_context.hash(user.password)
    create_user(user.nombre, user.email, hashed_password)
    return {"msg": "Usuario registrado"}

@router.post("/auth/login")
def login(user: UserLogin):
    db_user = get_user_by_email(user.email)
    if not db_user:
        raise HTTPException(status_code=400, detail="Credenciales inválidas")

    if not pwd_context.verify(user.password, db_user["hashed_password"]):
        raise HTTPException(status_code=400, detail="Credenciales inválidas")

    token = create_access_token({"sub": db_user["email"]})
    return {"access_token": token, "token_type": "bearer"}
