import hashlib
import secrets
import hmac


def hash_password(password: str) -> str:

    salt = secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        600000
    )

    return f"{salt}${hashed.hex()}"


def verify_password(password: str, stored_password: str) -> bool:

    try:
        salt, stored_hash = stored_password.split("$")

        hashed = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt.encode(),
            600000
        )

        return hmac.compare_digest(
            hashed.hex(),
            stored_hash
        )

    except ValueError:
        return False