import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("0.0.0.0", 5000))
server.listen(5)

print("Server berjalan...")
print("Menunggu koneksi client...")

while True:
    conn, addr = server.accept()

    print("Client terhubung:", addr)

    pesan = conn.recv(1024).decode()

    print("Pesan dari client:", pesan)

    conn.send(pesan.encode())

    conn.close()