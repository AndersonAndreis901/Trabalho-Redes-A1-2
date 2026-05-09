from machine import Pin
import network
import socket
import time

# colocar a rede wifi que esta usando
ssid = "Nome da rede"
senha = "senha da rede"

play = Pin(23, Pin.OUT)

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(ssid, senha)

print("Conectando")

while not wifi.isconnected():
    time.sleep(1)

ip = wifi.ifconfig()[0]

print("Conectado")
print("IP:", ip)

addr = socket.getaddrinfo('0.0.0.0', 1234)[0][-1]

s = socket.socket()
s.bind(addr)
s.listen(1)

print("Socket rodando na porta 1234\n")

while True:
    cl, addr = s.accept()

    print("Conectado:", addr)

    data = cl.recv(1024)
    msg = data.decode()

    print("Recebido:", msg)

    if msg == "play":
        print("Tocando audio\n")

        play.on()
        time.sleep(1)
        play.off()

    cl.close()