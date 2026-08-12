import socket

# Create client socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect
client.connect(("localhost", 5000))

# User input
message = input("Enter Message: ")

# Send
client.send(message.encode())

# Receive echo
echo = client.recv(1024).decode()

print("Echo from Server:", echo)

# Close
client.close()

print("Client Closed")