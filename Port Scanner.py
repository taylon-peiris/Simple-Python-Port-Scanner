import socket

print("-----TP's Port Scanner-----")
print()

#Please enter a valid ip address so it will work
target = input("Enter the IP Address: ")
ports = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445, 3306]

print(f"Scanning {target}...")
print()

print("----------------------------------------------------------------------------------------")
for port in ports:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((target, port))

    if result == 0:
        print(f"Port {port}: OPEN")
    else:
        print(f"Port {port}: CLOSED")

    sock.close()
print("----------------------------------------------------------------------------------------")

print()
print("-----Scan complete.-----")
print()

