# 💬 LAN Chat Application

A simple yet powerful LAN-based chat application built with Python sockets and multithreading.  
It allows multiple users on the same local network to communicate in real time.

---

## ✨ Features

- Supports multiple clients simultaneously
- Username-based chat system
- Public messaging for all users
- Private messages using `@username`
- Multithreaded server for smooth communication
- Message logging

---

## 🛠 Technologies Used

- Python
- Socket Programming
- Threading

---

## 🚀 How to Run

### 1️⃣ Start the Server

Run this on one machine in the LAN:

```bash
python server.py
```

### 2️⃣ Start a Client

Run this on the same or another machine connected to the same network:

```bash
python client.py
```

### 3️⃣ Chat

Send public messages normally

Send private messages using:

```text
@username your message
```

---

## 🎯 Purpose

This project was created to practice:

- Networking fundamentals
- Client–server architecture
- Multithreading in Python
