import socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

print("Connecting to server...")
client_socket.connect(('localhost', 5080))

while True:
    message = str(input("type 'exit' to quit: "))

    client_socket.send(message.encode('utf-8'))

    if message.lower() == 'exit':
        break   

client_socket.close()