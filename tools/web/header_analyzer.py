import requests

SECURITY_HEADERS = [
    "Content-Security-Policy",
    "Strict-Transport-Security",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy",
    "Permissions-Policy"
]

def analyze_headers(url):
    results = []

    try:
        response = requests.get(url, timeout=5)
        headers = response.headers

        results.append(f"Status Code: {response.status_code}\n")

        for header in SECURITY_HEADERS:
            if header in headers:
                results.append(f"✅ {header}: {headers[header]}")
            else:
                results.append(f"❌ Missing: {header}")

    except Exception as e:
        results.append(f"❌ Error: {e}")

    return "\n".join(results)
