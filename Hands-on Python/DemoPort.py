import sys
import socket

ips = ["127.0.0.1"]
for ip in ips:
    try:
        hostname = socket.gethostbyname(ip)
        soc = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        for port in range(1, 65536):
            result = soc.connect_ex((hostname, port))
            if result == 0:
                print(f'Port {port} is open')
            soc.close()
    except KeyboardInterrupt:
        print("KeyboardInterrupt")
    except socket.gaierror:
        print("invalid host")
    except:
        print(sys.exc_info()[1])
