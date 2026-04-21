import random
import string

def generate_password(length=16):
    if length < 6:
        return "❌ Length must be at least 4"

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ''.join(random.choice(characters) for _ in range(length))

    return password
