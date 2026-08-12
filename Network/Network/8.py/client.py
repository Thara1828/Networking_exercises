import socket

# Create client socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect
client.connect(("localhost", 5000))

# Get sentence
sentence = input("Enter a sentence: ")

# Send sentence
client.send(sentence.encode())

# Receive word count
count = client.recv(1024).decode()

print("Total Words =", count)

# Close
client.close()

print("Client Closed")