import requests

def test_sql_injection(url):
    payloads = ["'", "' OR '1'='1"]
    results = []

    for payload in payloads:
        test_url = url + payload

        try:
            response = requests.get(test_url, timeout=2)

            if "error" in response.text.lower():
                results.append(f"[⚠️] Possible SQL Injection → Payload: {payload}")
            else:
                results.append(f"[✓] Safe → Payload: {payload}")

        except Exception as e:
            results.append(f"[❌] Error: {e}")

    return "\n".join(results)
