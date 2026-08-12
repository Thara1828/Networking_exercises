import socket

# Create server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind
server.bind(("localhost", 5000))

# Listen
server.listen(1)

print("Echo Server is Waiting...")

# Accept client
client, address = server.accept()

print("Client Connected:", address)

# Receive message
message = client.recv(1024).decode()

print("Received:", message)

# Send same message back
client.send(message.encode())

print("Echo Sent")

# Close
client.close()
server.close()

print("Server Closed")