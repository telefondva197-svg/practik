import json
import socket
import threading
from datetime import datetime

HOST = "0.0.0.0"
PORT = 5000
MAX_MSG_LEN = 500

clients = {}
clients_lock = threading.Lock()
send_lock = threading.Lock()
log_lock = threading.Lock()


def get_time():
    return datetime.now().strftime("%H:%M:%S")


def save_log(text):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with log_lock:
        with open("chat.log", "a", encoding="utf-8") as f:
            f.write(f"[{now}] {text}\n")


def send_packet(sock, packet):
    data = json.dumps(packet, ensure_ascii=False) + "\n"
    sock.sendall(data.encode("utf-8"))


def send_one(client_sock, packet):
    with send_lock:
        try:
            send_packet(client_sock, packet)
        except OSError:
            pass


def broadcast(packet):
    with clients_lock:
        recipients = list(clients.keys())

    failed = []
    with send_lock:
        for client_sock in recipients:
            try:
                send_packet(client_sock, packet)
            except OSError:
                failed.append(client_sock)

    for client_sock in failed:
        remove_client(client_sock)


def remove_client(client_sock):
    with clients_lock:
        name = clients.pop(client_sock, None)

    try:
        client_sock.close()
    except OSError:
        pass

    if name:
        t = get_time()
        print(f"[{t}] [ОТКЛЮЧЕНИЕ] {name}")
        save_log(f"[ОТКЛЮЧЕНИЕ] {name}")
        broadcast({
            "type": "system",
            "time": t,
            "text": f"{name} покинул чат"
        })


def handle_client(client_sock, address):
    name = None
    buffer = b""
    try:
        while True:
            chunk = client_sock.recv(4096)
            if not chunk:
                break
            buffer += chunk

            while b"\n" in buffer:
                raw_line, buffer = buffer.split(b"\n", 1)
                if not raw_line:
                    continue

                packet = json.loads(raw_line.decode("utf-8"))

                if packet.get("type") == "join":
                    user_name = str(packet.get("name", "")).strip()
                    if not user_name:
                        send_one(client_sock, {
                            "type": "system",
                            "time": get_time(),
                            "text": "Имя не может быть пустым"
                        })
                        return

                    name = user_name[:25]
                    with clients_lock:
                        clients[client_sock] = name

                    t = get_time()
                    print(f"[{t}] [ПОДКЛЮЧЕНИЕ] {name}: {address}")
                    save_log(f"[ПОДКЛЮЧЕНИЕ] {name}: {address}")
                    broadcast({
                        "type": "system",
                        "time": t,
                        "text": f"{name} присоединился к чату"
                    })

                elif packet.get("type") == "message" and name:
                    message = str(packet.get("text", "")).strip()
                    if not message:
                        continue

                    if message == "/users":
                        with clients_lock:
                            users = ", ".join(clients.values())
                        send_one(client_sock, {
                            "type": "system",
                            "time": get_time(),
                            "text": f"В чате сейчас: {users}"
                        })

                    elif message == "/time":
                        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        send_one(client_sock, {
                            "type": "system",
                            "time": get_time(),
                            "text": f"Время на сервере: {now}"
                        })

                    elif message == "/to" or message.startswith("/to "):
                        parts = message.split(" ", 2)
                        if len(parts) < 3 or not parts[2].strip():
                            send_one(client_sock, {
                                "type": "system",
                                "time": get_time(),
                                "text": "Формат команды: /to Имя текст"
                            })
                            continue

                        target_name = parts[1].strip()
                        pm_text = parts[2].strip()

                        if len(pm_text) > MAX_MSG_LEN:
                            send_one(client_sock, {
                                "type": "system",
                                "time": get_time(),
                                "text": f"Сообщение длиннее {MAX_MSG_LEN} символов"
                            })
                            continue

                        target_socks = []
                        with clients_lock:
                            for sock, user in clients.items():
                                if user == target_name:
                                    target_socks.append(sock)

                        if not target_socks:
                            send_one(client_sock, {
                                "type": "system",
                                "time": get_time(),
                                "text": f"Пользователь {target_name} не найден"
                            })
                            continue

                        t = get_time()
                        pm_packet = {
                            "type": "private",
                            "time": t,
                            "from": name,
                            "to": target_name,
                            "text": pm_text
                        }
                        print(f"[{t}] [ЛС] {name} -> {target_name}: {pm_text}")
                        save_log(f"[ЛС] {name} -> {target_name}: {pm_text}")

                        for target_sock in target_socks:
                            send_one(target_sock, pm_packet)
                        if client_sock not in target_socks:
                            send_one(client_sock, pm_packet)

                    else:
                        if len(message) > MAX_MSG_LEN:
                            send_one(client_sock, {
                                "type": "system",
                                "time": get_time(),
                                "text": f"Сообщение длиннее {MAX_MSG_LEN} символов"
                            })
                            continue

                        t = get_time()
                        print(f"[{t}] [СООБЩЕНИЕ] {name}: {message}")
                        save_log(f"[СООБЩЕНИЕ] {name}: {message}")
                        broadcast({
                            "type": "message",
                            "time": t,
                            "name": name,
                            "text": message
                        })
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
        print(f"[ОШИБКА] {address}: {error}")
        save_log(f"[ОШИБКА] {address}: {error}")
    finally:
        remove_client(client_sock)


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()

    print(f"Сервер запущен на порту {PORT}")
    print("Ожидание подключений. Для остановки нажмите Ctrl+C.")

    try:
        while True:
            client_sock, address = server.accept()
            thread = threading.Thread(
                target=handle_client,
                args=(client_sock, address),
                daemon=True
            )
            thread.start()
    except KeyboardInterrupt:
        print("\nСервер останавливается...")
    finally:
        with clients_lock:
            connected = list(clients.keys())
            clients.clear()
        for client_sock in connected:
            try:
                client_sock.close()
            except OSError:
                pass
        server.close()


if __name__ == "__main__":
    main()
