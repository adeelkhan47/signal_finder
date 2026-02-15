import os
import secrets
import string


def get_filename_only(file_path: str) -> str:
    return os.path.basename(file_path)


def generate_password(length=10):
    # Allowed special characters — adjust to your requirements
    allowed_specials = "!&*"

    if length < 4:
        raise ValueError("Password length must be at least 4")

    # Ensure at least one of each type
    password = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(allowed_specials)
    ]

    # Fill the rest with allowed characters
    all_chars = string.ascii_letters + string.digits + allowed_specials
    password += [secrets.choice(all_chars) for _ in range(length - 4)]

    # Shuffle for randomness
    secrets.SystemRandom().shuffle(password)

    return ''.join(password)