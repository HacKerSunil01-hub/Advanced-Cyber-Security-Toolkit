import requests
from datetime import datetime
from tools.web.header_analyzer import analyze_headers
from tools.web.sql_detector import test_sql_injection

def generate_vulnerability_report(url):
    if not url.startswith("http"):
        url = "https://" + url

    lines = []
    lines.append("=== Vulnerability Report ===")
    lines.append(f"Target: {url}")
    lines.append(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("")

    risk_score = 0

    # Basic Web Info
    lines.append("[Basic Web Info]")
    try:
        response = requests.get(url, timeout=5)
        elapsed = round(response.elapsed.total_seconds(), 3)

        server = response.headers.get("Server", "Not Found")
        content_type = response.headers.get("Content-Type", "Not Found")

        lines.append(f"Status Code: {response.status_code}")
        lines.append(f"Response Time: {elapsed} sec")
        lines.append(f"Server: {server}")
        lines.append(f"Content-Type: {content_type}")

        if response.status_code >= 400:
            risk_score += 1
    except Exception as e:
        lines.append(f"Error: {e}")
        lines.append("")
        lines.append("Risk Level: High")
        lines.append("Recommendation: Verify target availability and DNS/network access.")
        return "\n".join(lines)

    lines.append("")

    # Header Analysis
    lines.append("[Security Headers]")
    header_result = analyze_headers(url)
    lines.append(header_result)

    missing_count = header_result.count("❌ Missing:")
    risk_score += min(missing_count, 3)

    lines.append("")

    # SQL / Injection Risk
    lines.append("[Injection Risk]")
    try:
        if "=" in url:
            sql_result = test_sql_injection(url)
            lines.append(sql_result)

            if "Possible SQL Injection" in sql_result or "[⚠️]" in sql_result:
                risk_score += 2
        else:
            lines.append("No URL parameter found. Injection test skipped.")
    except Exception as e:
        lines.append(f"Error during injection analysis: {e}")

    lines.append("")

    # Final Risk Level
    if risk_score <= 1:
        risk = "Low"
    elif risk_score <= 3:
        risk = "Medium"
    else:
        risk = "High"

    lines.append(f"Risk Level: {risk}")

    # Recommendation
    lines.append("")
    lines.append("[Recommendation]")
    if risk == "Low":
        lines.append("Basic security posture looks acceptable. Continue strengthening headers and input validation.")
    elif risk == "Medium":
        lines.append("Review missing security headers and improve request/input validation.")
    else:
        lines.append("Investigate missing protections and possible injection risks immediately in an authorized lab environment.")

    return "\n".join(lines)
