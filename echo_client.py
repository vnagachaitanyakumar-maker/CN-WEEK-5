import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(('localhost', 5000))

print("Connected to Echo Server")

while True:
    message = input("Enter message: ")

    client.send(message.encode())

    if message.lower() == "exit":
        break

    response = client.recv(1024).decode()

    print("Echo from Server:", response)

client.close()