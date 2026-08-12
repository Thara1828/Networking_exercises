import socket

# Create server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind IP and Port
server.bind(("localhost", 5000))

# Listen for one client
server.listen(1)

print("Server is waiting for a client...")

# Accept client connection
client, address = server.accept()

print("Client Connected!")
print("Client Address:", address)

# Receive message
message = client.recv(1024).decode()

print("Message Received:", message)

# Close connections
client.close()
server.close()

print("Server Closed")