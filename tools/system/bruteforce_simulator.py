def load_wordlist(file_path):
    try:
        with open(file_path, "r") as f:
            return f.readlines()
    except Exception:
        return []


def brute_force(target_password, wordlist):
    attempts = 0

    for word in wordlist:
        attempts += 1
        word = word.strip()

        if word == target_password:
            return f"✅ Password found: {word} (Attempts: {attempts})"

    return f"❌ Password not found (Attempts: {attempts})"
