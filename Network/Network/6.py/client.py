import socket

# Create client socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client.connect(("localhost", 5000))

# Send message
message = "Hello Server"
client.send(message.encode())

print("Message Sent:", message)

# Receive reply
reply = client.recv(1024).decode()

print("Server Reply:", reply)

# Close connection
client.close()

print("Client Closed")credits