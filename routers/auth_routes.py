from fastapi import APIRouter, HTTPException, status
from database import supabase
from models.user_models import (
    UserRegister, UserLogin, UserActionResponse, TokenResponse, UserResponse)
from security import (hash_Password, verify_Password, create_access_token)

from dependencies import CurrentUser

# API router Instcance

router = APIRouter(
    prefix='/auth',
    tags=["Auth"]
)


@router.get(
    '/me',
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
def get_my_profile(current_user: CurrentUser):
    return current_user


@router.post(
    '/register',
    response_model=UserActionResponse,
    status_code=status.HTTP_201_CREATED
)

# User Register(/register)

@router.post('/register', response_model=UserActionResponse, status_code=status.HTTP_201_CREATED)
def register_user(user: UserRegister):
    normalized_email = str(user.email).strip().lower()
    try:
        existing_user_response = supabase.table("users").select(
            "id").eq("email", normalized_email).execute()

    except Exception as error:
        print("Registration error:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Unable to register user")

    if existing_user_response.data:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="Email already exists")

# Hashing the password
    try:
        hashed_password = hash_Password(user.password)

    except Exception as error:
        print("Hashing error: ", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to hash the password")

# User Object
    user_data = {
        "full_name": user.full_name.strip(),
        "email": normalized_email,

        # Given by backend

        "password_hash": hashed_password,
        "role": "user",
        "is_active": True
    }
    try:
        created_user_response = supabase.table("users").insert(user_data).select(
            "id, full_name, email, role, is_active, created_at").execute()

    except Exception as error:
        print("Register error:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Unable to register the user")

    if not created_user_response.data:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Unable to create user")

    return {
        "message": "Registration successful",
        "user": created_user_response.data[0]
    }

# User Login (/login)


@router.post("/login", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def user_login(user: UserLogin):
    normalized_email = str(user.email).strip().lower()

    try:
        user_response = supabase.table("users").select(
            "*").eq("email", normalized_email).execute()

    except Exception as error:
        print("Login error: ", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to fetch user")

    if not user_response.data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

    stored_user = user_response.data[0]

    # Verify Password
    try:
        is_valid_password = verify_Password(
            original_password=user.password, hashed_password=stored_user["password_hash"])

    except Exception as error:
        print("Password verify error:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to login")

    if not is_valid_password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

    if not stored_user["is_active"]:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail="Account is in inactive state")

    try:
        access_token = create_access_token(
            user_id=str(stored_user["id"])
        )
    except Exception as error:
        print("Access token error:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Unable to complete login")

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
