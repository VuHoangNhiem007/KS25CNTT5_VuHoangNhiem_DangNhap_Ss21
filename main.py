import bcrypt

def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    
    hashed = bcrypt.hashpw(password=password.encode("utf-8"), salt=salt)
    
    return hashed.decode("utf-8")
    
def verify_password(plain_password: str, hashed_password: str) -> bool:
    verify = bcrypt.checkpw(plain_password.encode("utf-8"),hashed_password.encode("utf-8"))
    
    return verify

hashed_password = hash_password("123456")

is_valid_1 = verify_password("123456", hashed_password)
is_valid_2 = verify_password("123455", hashed_password)
    
print(is_valid_1)
print(is_valid_2)