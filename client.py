import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 5000))

print("Terhubung ke server!")

pesan = input("Masukkan pesan: ")

client.send(pesan.encode())

balasan = client.recv(1024).decode()

print("Balasan server:", balasan)

client.close()