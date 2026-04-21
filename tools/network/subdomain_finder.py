import requests

COMMON_SUBDOMAINS = [
    "www", "mail", "ftp", "test", "dev", "api", "admin",
    "blog", "shop", "staging", "portal", "webmail"
]

def find_subdomains(domain):
    found = []

    for sub in COMMON_SUBDOMAINS:
        url = f"http://{sub}.{domain}"
        try:
            response = requests.get(url, timeout=0.5)
            if response.status_code < 400:
                found.append(url)
        except requests.RequestException:
            pass

    return found
