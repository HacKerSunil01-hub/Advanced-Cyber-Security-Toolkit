import socket

def scan_ports(target, start_port, end_port):
    open_ports = []

    try:
        start_port = int(start_port)
        end_port = int(end_port)
    except ValueError:
        return ["Invalid port range"]

    if start_port < 1 or end_port > 65535 or start_port > end_port:
        return ["Invalid port range"]

    for port in range(start_port, end_port + 1):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)

            result = sock.connect_ex((target, port))

            if result == 0:
                open_ports.append(port)

            sock.close()

        except Exception:
            continue

    return open_ports
