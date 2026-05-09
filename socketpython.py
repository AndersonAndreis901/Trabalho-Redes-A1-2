import socket

#colocar ip que foi gerado no thonny
ip = "192.168.0.XXX"  
port = 1234

s = socket.socket()
s.connect((ip, port))

print("Enviando comando")
s.send("play".encode())

s.close()
print("Audio acionado!")

