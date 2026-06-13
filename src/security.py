import hashlib


def hashed_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def chek_password(pin,pverf):
    if hashed_password(pin) == pverf:
        return True
    else:
        return False
