# create http server using tcp socket

import socket

# tcp_socket = socket.create_server("127.0.0.1")
with socket.create_server(("127.0.0.1", 8000)) as server:
    while True:
        skt, addr = server.accept()
        request = skt.recv(1024).decode("utf-8")
        print(request)
        response = "HTTP/1.1 200 OK\nContent-Type: text/plain\n\nHello, World!"
        skt.sendall(response.encode())
        skt.close()
