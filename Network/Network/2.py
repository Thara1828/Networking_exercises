import socket

'''# Import socket module
import socket


# Get computer hostname
hostname = socket.gethostname()


# Display hostname
print("Computer Hostname:", hostname)


# Get IP address of current computer
ip_address = socket.gethostbyname(hostname)


# Display IP address
print("Computer IP Address:", ip_address)


# Find Google's IP address
google_ip = socket.gethostbyname("www.google.com")


# Display Google IP
print("Google IP Address:", google_ip))'''



websites = [
    "www.google.com",
    "www.amazon.com",
    "www.microsoft.com"
]


for site in websites:
    ip = socket.gethostbyname(site)
    print(site, ":", ip)