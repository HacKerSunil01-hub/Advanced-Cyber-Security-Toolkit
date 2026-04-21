import re

def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[!@#$%^&*]", password):
        score += 1

    if score <= 2:
        return "❌ Weak Password"
    elif score == 3:
        return "⚠️ Medium Strength"
    elif score == 4:
        return "⚠️ Medium+ (Almost Strong)"
    else:
        return "✅ Strong Password 🔐"
