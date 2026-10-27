import socket
import utils

def port_scan(address, port, timeout):

    if not utils.valid_address_verification(address) or not utils.valid_port_verification(port):
        print("Invalid address or port")
        return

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

    finally:
        sock.close()


def multi_port_scan(address, port_start, port_end, timeout):

    if not utils.valid_address_verification(address) or not utils.valid_port_verification(port_start) or not utils.valid_port_verification(port_end):
        print("Invalid address or port")
        return

    for i in range(port_start, port_end+1):
        port_scan(address, i, timeout)