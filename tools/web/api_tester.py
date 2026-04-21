import requests
import json

def send_request(url, method="GET", data=None):
    try:
        headers = {
            "User-Agent": "CyberToolkit/1.0"
        }

        if method == "GET":
            response = requests.get(url, headers=headers, timeout=5)

        elif method == "POST":
            response = requests.post(url, json=data, headers=headers, timeout=5)

        else:
            return {"error": "Unsupported HTTP method"}

        try:
            body = response.json()
            formatted_body = json.dumps(body, indent=2)
        except Exception:
            formatted_body = response.text[:1000]

        return {
            "status_code": response.status_code,
            "headers": dict(response.headers),
            "body": formatted_body
        }

    except requests.exceptions.RequestException as e:
        return {"error": str(e)}
