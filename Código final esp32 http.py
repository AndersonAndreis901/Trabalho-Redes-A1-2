from machine import Pin
import network
import socket
import time

# colocar a rede wifi que esta usando
ssid = "Nome rede"
senha = "Senha rede"

play = Pin(23, Pin.OUT)
rec = Pin(22, Pin.OUT)

play.off()
rec.off()

ultimo_play = 0

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(ssid, senha)

print("Conectando")
while not wifi.isconnected():
    time.sleep(1)

ip = wifi.ifconfig()[0]
print("Conectado")
print("Acesse: http://" + ip)

addr = socket.getaddrinfo('0.0.0.0', 80)[0][-1]

try:
    s.close()
except:
    pass

s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

s.bind(addr)
s.listen(1)

print("Servidor rodando\n")

while True:
    cl, addr = s.accept()

    request = cl.recv(1024)
    request_str = request.decode()

    try:
        linha = request_str.split('\n')[0]
        caminho = linha.split(' ')[1]
    except:
        caminho = '/'

    if caminho == '/play':
        agora = time.time()

        if agora - ultimo_play > 2:
            print("Cliente:", addr)
            print("Tocando audio\n")

            rec.off()
            play.on()
            time.sleep(1)
            play.off()

            ultimo_play = agora

        cl.send("HTTP/1.1 204 No Content\r\n\r\n")
        cl.close()
        continue

    elif caminho == '/rec_on':
        print("Cliente:", addr)
        print("Gravando\n")

        play.off()
        rec.on()

        cl.send("HTTP/1.1 204 No Content\r\n\r\n")
        cl.close()
        continue

    elif caminho == '/rec_off':
        print("Parou gravação\n")

        rec.off()

        cl.send("HTTP/1.1 204 No Content\r\n\r\n")
        cl.close()
        continue

    response = """HTTP/1.1 200 OK

<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Sistema IoT de Áudio com ESP32</title>
    <style>
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
            color: white;
            text-align: center;
        }

        .container {
            margin-top: 80px;
        }

        h1 {
            font-size: 32px;
            margin-bottom: 10px;
        }

        p {
            font-size: 18px;
            color: #ccc;
        }

        button {
            margin-top: 20px;
            padding: 20px 50px;
            font-size: 20px;
            border: none;
            border-radius: 12px;
            cursor: pointer;
            transition: 0.3s;
        }

        .play {
            background-color: #00c853;
            color: white;
        }

        .play:hover {
            background-color: #00e676;
            transform: scale(1.05);
        }

        .rec {
            background-color: #d50000;
            color: white;
        }

        .rec:hover {
            background-color: #ff1744;
            transform: scale(1.05);
        }

        .card {
            background-color: rgba(0,0,0,0.3);
            padding: 30px;
            border-radius: 15px;
            display: inline-block;
        }
    </style>
</head>

<body>
    <div class="container">
        <div class="card">
            <h1>Sistema IoT de Controle de Áudio</h1>
            <p>ESP32 + ISD1820</p>
            <p>Clique para tocar ou segure para gravar áudio</p>

            <button class="play" onclick="fetch('/play')">
                Tocar Áudio
            </button>

            <br>

            <button class="rec"
                onmousedown="fetch('/rec_on')"
                onmouseup="fetch('/rec_off')"
                ontouchstart="fetch('/rec_on')"
                ontouchend="fetch('/rec_off')">
                Gravar (segure)
            </button>
        </div>
    </div>
</body>
</html>
"""

    cl.send(response)
    cl.close()