import os

def generate_wordlist(name, dob, city):
    words = set()

    name = name.lower()
    city = city.lower()

    # Extract DOB parts
    year = dob[-4:] if len(dob) >= 4 else ""
    day = dob[:2] if len(dob) >= 2 else ""

    # Base combinations
    words.add(name)
    words.add(name + "123")
    words.add(name + "@123")
    words.add(name + "2024")
    words.add(name + "_" + city)
    words.add(city + "123")
    words.add(name + year)
    words.add(name + day)
    words.add(name + city)
    words.add(name + "@" + city)

    # Extra patterns
    for num in ["123", "007", "999", "111"]:
        words.add(name + num)
        words.add(city + num)

    # Save file
    os.makedirs("reports/wordlists", exist_ok=True)
    file_path = "reports/wordlists/custom_wordlist.txt"

    with open(file_path, "w") as f:
        for w in sorted(words):
            f.write(w + "\n")

    return file_path, len(words)
