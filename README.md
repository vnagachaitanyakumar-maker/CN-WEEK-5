# Echo Client and Echo Server Using TCP

## 📌 Project Description

This project implements an Echo Client and Echo Server application using Python socket programming and the TCP (Transmission Control Protocol).

The client sends a message to the server, and the server returns the same message to the client. This demonstrates connection-oriented communication using the transport layer protocol.

## 🎯 Aim

To implement an Echo Client and Echo Server using TCP socket programming in Python.

## 🛠️ Technologies Used

- Python 3
- TCP Protocol
- Socket Programming
- Visual Studio Code

## 📂 Project Structure

```text
Echo_Application/
│
├── echo_server.py
├── echo_client.py
├── screenshots/
│   ├── server.png
│   └── client.png
│
└── README.md
```

## ⚙️ Features

- Establishes TCP connection between client and server.
- Sends messages from client to server.
- Server returns the same message.
- Displays received messages on the client side.
- Supports continuous communication.
- Terminates communication using the `exit` command.

## 🚀 How to Run

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### Step 2: Open the Project Folder

```bash
cd Echo_Application
```

### Step 3: Start the Echo Server

Open the first terminal:

```bash
python echo_server.py
```

### Step 4: Start the Echo Client

Open another terminal:

```bash
python echo_client.py
```

### Step 5: Send Messages

Enter a message in the client terminal.

The server receives the message and sends the same message back.

## 💻 Sample Output

### Server Output

```text
Echo Server is waiting for connection...
Connected to: ('127.0.0.1', 50000)

Client: Hello
Client: How are you?
Client disconnected
```

### Client Output

```text
Connected to Echo Server

Enter message: Hello
Echo from Server: Hello

Enter message: How are you?
Echo from Server: How are you?

Enter message: exit
```

## 📸 Screenshots

### 1. Echo Server Execution & CLIENT

![Echo Server]<img width="1600" height="654" alt="WhatsApp Image 2026-12-21 at 2 47 35 PM" src="https://github.com/user-attachments/assets/2e8918cd-50ba-4ef2-acfa-666f6a304973" />




## 📚 Concepts Covered

- TCP (Transmission Control Protocol)
- Client-Server Architecture
- Socket Programming
- IP Address and Port Number
- `socket()`
- `bind()`
- `listen()`
- `accept()`
- `connect()`
- `sendall()` and `recv()`

## ✅ Result

Successfully implemented an Echo Client and Echo Server using TCP socket programming in Python. The server receives messages from the client and returns the same messages.

## 👨‍💻 Author

**Chaitanya**

B.Tech – Computer Science and Engineering
