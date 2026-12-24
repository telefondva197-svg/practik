import json
import socket
import threading

HOST = "127.0.0.1"
PORT = 5000
MAX_MSG_LEN = 500


def send_packet(sock, packet):
    data = json.dumps(packet, ensure_ascii=False) + "\n"
    sock.sendall(data.encode("utf-8"))


def receive_messages(sock):
    buffer = b""
    try:
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                print("\nСервер закрыл соединение.")
                break
            buffer += chunk

            while b"\n" in buffer:
                raw_line, buffer = buffer.split(b"\n", 1)
                if not raw_line:
                    continue

                packet = json.loads(raw_line.decode("utf-8"))
                kind = packet.get("type")
                t = packet.get("time", "")

                if kind == "system":
                    print(f"\n[{t}] [СИСТЕМА] {packet.get('text', '')}")
                elif kind == "message":
                    print(
                        f"\n[{t}] [{packet.get('name', 'Пользователь')}] "
                        f"{packet.get('text', '')}"
                    )
                elif kind == "private":
                    print(
                        f"\n[{t}] [ЛС {packet.get('from', '')} -> {packet.get('to', '')}] "
                        f"{packet.get('text', '')}"
                    )

                print("> ", end="", flush=True)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
        print(f"\nОшибка получения данных: {error}")


def main():
    while True:
        name = input("Введите ваше имя: ").strip()
        if not name:
            print("Имя не может быть пустым.")
        elif len(name) > 25:
            print("Имя не должно быть длиннее 25 символов.")
        else:
            break

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))
        send_packet(client, {"type": "join", "name": name})

        print("Вы подключились к чату.")
        print("Введите сообщение. Команды: /users, /time, /to Имя текст, /quit.")

        receiver = threading.Thread(
            target=receive_messages,
            args=(client,),
            daemon=True
        )
        receiver.start()

        while True:
            message = input("> ")
            if message.strip() == "/quit":
                break
            if not message.strip():
                continue
            if not message.strip().startswith("/to ") and len(message.strip()) > MAX_MSG_LEN:
                print(f"Сообщение слишком длинное (максимум {MAX_MSG_LEN} символов).")
                continue
            send_packet(client, {
                "type": "message",
                "text": message.strip()
            })
    except (KeyboardInterrupt, EOFError):
        pass
    except ConnectionRefusedError:
        print("Сервер отклонил подключение. Проверьте, запущен ли он.")
    except TimeoutError:
        print("Истекло время ожидания ответа от сервера.")
    except OSError as error:
        print(f"Сетевая ошибка: {error}")
    finally:
        try:
            client.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
        client.close()
        print("Клиент завершил работу.")


if __name__ == "__main__":
    main()
