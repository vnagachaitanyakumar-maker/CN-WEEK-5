import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(('localhost', 5000))

server.listen(1)

print("Echo Server is waiting for connection...")

conn, addr = server.accept()

print("Connected to:", addr)

while True:
    message = conn.recv(1024).decode()

    if message.lower() == "exit":
        print("Client disconnected")
        break

    print("Client:", message)

    conn.send(message.encode())

conn.close()
server.close()