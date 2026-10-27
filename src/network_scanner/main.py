import scanner

def main():

    timeout = 1.0

    while(1):
        print()
        print("=== NETWORK SCANNER ===")
        print("1 - Single port scan")
        print("2 - Multiple port scans")
        print("3 - Modify timeout")
        print("4 - Quit")
        choice = int(input("Choose an option : "))

        match choice:
            case 1: 
                address = input("Enter an address : ")
                port = int(input("Enter a port (0-65535) : "))

                scanner.port_scan(address, port, timeout)

            case 2:
                address = input("Enter an address : ")
                port_start = int(input("Enter a starting port : "))
                port_end = int(input("Enter an ending port : "))
                scanner.multi_port_scan(address, port_start, port_end, timeout)

            case 3:
                timeout = float(input("Enter a timeout duration : "))

            case 4:
                break

    print("Program closed")
    return

if __name__ == "__main__":
    main()