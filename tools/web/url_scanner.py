import requests
import time

def scan_url(url):
    result = {}

    try:
        start_time = time.time()

        response = requests.get(url, timeout=5)

        end_time = time.time()

        result["status_code"] = response.status_code
        result["response_time"] = round(end_time - start_time, 3)
        result["server"] = response.headers.get("Server", "Not Found")
        result["content_type"] = response.headers.get("Content-Type", "Not Found")

    except requests.exceptions.RequestException as e:
        result["error"] = str(e)

    return result
