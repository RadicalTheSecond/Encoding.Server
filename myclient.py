from socket import *

address = ("127.0.0.1", 9090)

with socket() as c: #client
    c.connect(address)
    while True:
        m = input(" -- ")
        c.sendall(m.encode()) # sendall sends only bytelike format so have to convert str to b. Gives error otherwise
                                                # wow looks like you can make it like << b"string" >>, or as << "string".encode() >>. thats neat
                                                # or with << bytes("string", "utf-8") >>.

        if not m:
            c.close()
            break
        cdata = c.recv(1024)
