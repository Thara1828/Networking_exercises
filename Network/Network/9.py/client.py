import socket

# Create client socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect
client.connect(("localhost", 5000))

# User Input
num1 = input("Enter First Number: ")

operator = input("Enter Operator (+,-,*,/): ")

num2 = input("Enter Second Number: ")

# Send data
message = f"{num1} {operator} {num2}"

client.send(message.encode())

# Receive Result
result = client.recv(1024).decode()

print("Result =", result)

# Close
client.close()

print("Client Closed")