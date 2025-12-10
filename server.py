import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind(('localhost', 5080))

server_socket.listen(1)
print("Server is waiting for connection on port 5080...")

conn,addr = server_socket.accept()
print(f"Connection connected from: {addr}")

while True:
    data = conn.recv(1024)
    if not data:
        break
    message = data.decode('utf-8')
    print(f"Client said: {message}")
    

conn.close()
server_socket.close()