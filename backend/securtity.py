from passlib.context import CryptoContext

pwd_ctx = CryptoContext(schemes=["argon2"], deprecated = "auto")

def hash_password(password: str) -> str:
    return pwd_ctx.hash(password)

def verify_password(password: str, hashed: str) -> bool:
    return pwd_ctx.verify(password, hashed)

