import socket
import threading

host = "0.0.0.0"
port = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen()
print(f"[SERVER] Running on port {port}")

clients = {}
lock = threading.Lock()


def handle_clients(client):
    try:
        client.send("Username".encode())
        username = client.recv(1024).decode().strip()
        with lock:
            clients[client] = username

        broadcast(f"[SERVER] {username} joined the chat".encode(), client)

        while True:
            message = client.recv(1024)
            if not message:
                break
            handle_message(client, message.decode())
    except Exception as e:
        print(f"[ERROR] {e}")
    finally:
        remove_client(client)


def broadcast(message, sender):
    with lock:
        for client in clients:
            if client != sender:
                client.send(message)


def handle_message(sender, message):
    username = clients[sender]
    if message.startswith("@"):
        target_name, msg = message[1:].split(" ", 1)
        send_private(sender, target_name, msg)
    else:
        broadcast(f"{username}: {message}".encode(), sender)
        log_messages(f"{username}: {message}")


def send_private(sender, target_name, msg):
    sender_name = clients[sender]
    with lock:
        for client, name in clients.items():
            if name == target_name:
                client.send(f"[PRIVATE] {sender_name}: {msg}".encode())
                return
    sender.send("[SERVER] User not found.".encode())  # fixed typo


def remove_client(client):
    with lock:
        username = clients.get(client, "Unknown")
        if client in clients:
            del clients[client]
    broadcast(f"[SERVER] {username} left the chat".encode(), client)
    client.close()


def log_messages(message):
    with open("chat.log", "a") as f:
        f.write(message + "\n")


while True:
    client, addr = server.accept()
    print(f"[NEW CONNECTION] {addr}")
    thread = threading.Thread(target=handle_clients, args=(client,))
    thread.start()
