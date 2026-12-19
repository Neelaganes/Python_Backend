from datetime import datetime,timedelta,timezone
import os

import jwt
from fastapi import Depends, HTTPException, status,FastAPI
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from pydantic import BaseModel,EmailStr,Field
from pwdlib import PasswordHash

app=FastAPI(title="Jwt Authentication")

secret_key=os.getenv(
    "JWT_SECRET_KEY",
    "local-development"
)

Algorithem="HS256"
Token_expire_minutes=30

password_hasher=PasswordHash.recommended()

users={}
bearer_scheme=HTTPBearer(auto_error=False)


class Register(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class login(BaseModel):
    email: EmailStr
    password: str 


def create_access_token(email: str)-> str:
    now=datetime.now(timezone.utc)

    payload={
        "sub":email,
        "iat":now,
        "exp":now+timedelta(minutes=Token_expire_minutes)
    }

    token=jwt.encode(
        payload,
        secret_key,
        algorithm=Algorithem,
    )

    return token

@app.get("/")
def home():
    return {"message":"Welcome to JWT Authentication"}

@app.post("/register",status_code=status.HTTP_201_CREATED)
def register(data: Register):
    email=str(data.email).lower()

    if email in users:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User already exists, please login instead"
        )

    users[email]={
        "email": email,
        "hashed_password": password_hasher.hash(data.password),
    }

    return {"message": "Register Successful","email":email}

@app.post("/login")
def login_user(data: login):
    email=str(data.email).lower()
    user=users.get(email)

    if (
        user is None or 
        not password_hasher.verify(
            data.password,
            user["hashed_password"])
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    access_token=create_access_token(email)

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in_minutes": Token_expire_minutes,
    }

def get_current_user(
    credentials: HTTPAuthorizationCredentials 
     | None = Depends(bearer_scheme)
):
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="bearier token missing",
            header={"WWW-Authenticate": "Bearer"}
        )

    token=credentials.credentials

    try:
        payload=jwt.decode(
            token,
            secret_key,
            algorithms=[Algorithem]
        )

        email=payload.get("sub")
        
        if not email:
            raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid token doesn't contain email"
                )
        
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired. Please login again.",
            headers={"WWW-Authenticate": "Bearer"}
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token,please login again",
            headers={"WWW-Authenticate": "Bearer"}
        )

    user=users.get(email)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found, please register and login again",
            headers={"WWW-Authenticate": "Bearer"}
        )
    return user

@app.get("/profile")
def get_profile(
    current_user: dict = Depends(get_current_user)
    ):
    return {
        "profile": {
            "email": current_user["email"]
        },
        "message": "Authentication successful!"
    }