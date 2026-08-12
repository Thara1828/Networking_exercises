import socket

# Create server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind
server.bind(("localhost", 5000))

# Listen
server.listen(1)

print("Word Counter Server is Waiting...")

# Accept client
client, address = server.accept()

print("Client Connected:", address)

# Receive sentence
sentence = client.recv(1024).decode()

print("Sentence Received:", sentence)

# Count words
word_count = len(sentence.split())

# Send count
client.send(str(word_count).encode())

print("Word Count Sent")

# Close connections
client.close()
server.close()

print("Server Closed")