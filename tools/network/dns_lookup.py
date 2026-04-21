import socket

def get_dns_info(domain):
    result = []

    try:
        # IP address
        ip = socket.gethostbyname(domain)
        result.append(f"🌐 IP Address: {ip}")

        # Reverse DNS
        try:
            host = socket.gethostbyaddr(ip)
            result.append(f"🔁 Reverse DNS: {host[0]}")
        except:
            result.append("⚠️ Reverse DNS not found")

    except Exception as e:
        return f"❌ Error resolving domain: {e}"

    # MX & NS using basic method (no dnspython)
    try:
        import subprocess

        mx = subprocess.getoutput(f"nslookup -type=mx {domain}")
        ns = subprocess.getoutput(f"nslookup -type=ns {domain}")

        result.append("\n📧 MX Records:\n" + mx)
        result.append("\n🧭 NS Records:\n" + ns)

    except:
        result.append("⚠️ MX/NS lookup failed")

    return "\n".join(result)
