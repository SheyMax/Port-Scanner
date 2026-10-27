import socket

def port_scan(address, port, timeout):

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)

        print(f"- {address}:{port} : ", end="")
        sock.connect((address, port))
        print("OPEN")

    except socket.timeout:
        print("FILTERED")

    except ConnectionRefusedError:
        print("CLOSE")

    sock.close()


def multi_port_scan(address, port_start, port_end, timeout):

    for i in range(port_start, port_end+1):
        port_scan(address, i, timeout)