import socket
import struct
import threading

HOST = "127.0.0.1"
PORT = 5001

def handle_client(conn, addr):
    print(f"Connected by {addr}")
    try:
        raw = conn.recv(4)
        if not raw:
            return
        filename_len = struct.unpack("I", raw)[0]
        filename = conn.recv(filename_len).decode()

        raw = conn.recv(8)
        filesize = struct.unpack("Q", raw)[0]
        print(f"Receiving file: {filename} ({filesize} bytes)")

        received = 0
        with open("received_" + filename, "wb") as f:
            while received < filesize:
                data = conn.recv(4096)
                if not data:
                    break
                f.write(data)
                received += len(data)
                print(f"[{addr}] {received}/{filesize} bytes", end="\r")

        print(f"\n[{addr}] File {filename} received successfully.")
    finally:
        conn.close()

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(5)

print(f"Server listening on {HOST}:{PORT} ...")

while True:
    conn, addr = server_socket.accept()
    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()
