from socket import *

# try:
#     # creating a socket
#     S = socket(AF_INET, SOCK_STREAM) 

#     # binding a socket to an adress
#     S.bind(("127.0.0.1", 9000)) 

#     # making a socket listen for info
#     S.listen()

#     hostaddr, port = S.accept()
#     print(hostaddr, port)

# finally: S.close()

address = ("127.0.0.1", 9090)
messages = []

with socket() as s: #socket
    s.bind(address)
    s.listen()
    addr, port = s.accept()
    # print(addr, port) == <socket.socket fd=288, family=2, type=1, proto=0, laddr=('127.0.0.1', 9090), raddr=('127.0.0.1', 64256)> ('127.0.0.1', 64256)
    # #addr = full socket info and stuff, port = actual address
    with addr:
        print(f"connected to {port}") #somehow forwards me to port 64256 idk why prob bc 9090 is taken??
                                      #actually a tcp port and its different??
        while True:
            data = addr.recv(1024)
            if not data: break
            messages.append(data.decode("utf-8"))            
            addr.sendall(data)

print(messages)
