import socket

# Create server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind
server.bind(("localhost", 5000))

# Listen
server.listen(5)

print("Multi-Client Server Started...")
print("Waiting for clients...\n")

client_count = 0

while True:

    # Accept client
    client, address = server.accept()

    client_count += 1

    print("--------------------------------")
    print("Client", client_count, "Connected")
    print("IP Address :", address[0])
    print("Port       :", address[1])

    # Receive message
    message = client.recv(1024).decode()

    print("Message :", message)

    # Close client
    client.close()

    print("Client Disconnected")
    print("Total Clients Served :", client_count)
    print("--------------------------------\n")