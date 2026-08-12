import socket

# Create client socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client.connect(("localhost", 5000))

# Send message
client.send("Hello Server".encode())

print("Message Sent Successfully!")

# Close connection
client.close()

print("Client Closed")