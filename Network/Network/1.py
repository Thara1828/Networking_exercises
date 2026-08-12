import socket

# Create a TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

print("TCP Socket Created Successfully!")
print(client_socket)

# Close the socket
client_socket.close()

print("Socket Closed Successfully!")

udp_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

print("UDP Socket Created Successfully!")
print(udp_socket)

udp_socket.close()
print("UDP Socket Closed Successfully!")