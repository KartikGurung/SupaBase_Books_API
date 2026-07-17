from pwdlib import PasswordHash

# Reuseable Instance :
password_hash = PasswordHash.recommended()

# Password Hashing Function :
def hash_Password(password: str) -> str:
    return password_hash.hash(password)

# To verify the Password :
def verify_Password(original_password: str, hashed_password: str) -> bool:
    return password_hash.verify(original_password, hashed_password)

