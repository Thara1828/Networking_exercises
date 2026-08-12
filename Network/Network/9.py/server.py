import socket

# Create server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind
server.bind(("localhost", 5000))

# Listen
server.listen(1)

print("Calculator Server is Waiting...")

# Accept client
client, address = server.accept()

print("Client Connected:", address)

# Receive data
data = client.recv(1024).decode()

# Split received data
num1, operator, num2 = data.split()

num1 = float(num1)
num2 = float(num2)

# Perform calculation
if operator == "+":
    result = num1 + num2

elif operator == "-":
    result = num1 - num2

elif operator == "*":
    result = num1 * num2

elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Cannot divide by zero"

else:
    result = "Invalid Operator"

# Send result
client.send(str(result).encode())

print("Result Sent")

# Close
client.close()
server.close()

print("Server Closed")