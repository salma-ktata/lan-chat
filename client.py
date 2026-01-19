import socket
import threading

host = "127.0.0.1"
port = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((host, port))


def receive():
    while True:
        try:
            print(client.recv(1024).decode())
        except:
            print("[DISCONNECTED]")
            break


def send():
    while True:
        msg = input("Message: ").strip()
        if msg:
            client.send(msg.encode())


if client.recv(1024).decode() == "Username":
    username = input("Username: ").strip()
    client.send(username.encode())


threading.Thread(target=receive, daemon=True).start()


send()
