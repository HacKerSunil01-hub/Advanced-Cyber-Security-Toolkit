import os
from datetime import datetime

def generate_report(content, filename="report.txt"):
    try:
        os.makedirs("reports", exist_ok=True)

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        full_content = f"=== Cyber Security Toolkit Report ===\n"
        full_content += f"Generated on: {timestamp}\n\n"
        full_content += content

        file_path = f"reports/{filename}"

        with open(file_path, "w") as f:
            f.write(full_content)

        return f"✅ Report saved: {file_path}"

    except Exception as e:
        return f"❌ Error generating report: {e}"
