import os
from datetime import datetime, timezone, timedelta
import jwt
from dotenv import load_dotenv
from pwdlib import PasswordHash

load_dotenv()

JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

if not JWT_SECRET_KEY:
    raise RuntimeError("JWT_SECRET_KEY is required")


# Reuseable Instance :
password_hash = PasswordHash.recommended()

# Password Hashing Function :


def hash_Password(password: str) -> str:
    return password_hash.hash(password)

# To verify the Password :


def verify_Password(original_password: str, hashed_password: str) -> bool:
    return password_hash.verify(original_password, hashed_password)

# Creating the access token :


def create_access_token(user_id: str) -> str:
    expiration_time = datetime.now(
        timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    token_payload = {
        "sub": user_id,
        "exp": expiration_time
    }

    encoded_token = jwt.encode(
        token_payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)

    return encoded_token
