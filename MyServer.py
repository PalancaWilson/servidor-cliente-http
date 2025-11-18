
from socket import *

# Cria o socket TCP do servidor
serverSocket = socket(AF_INET, SOCK_STREAM)

# Porta onde o servidor vai escutar
serverPort = 3316

# Associa o socket à porta
serverSocket.bind(('', serverPort))

# Permite até 1 cliente em espera
serverSocket.listen(1)

print("Servidor Web em execucao na porta", serverPort)

# Loop infinito: o servidor nunca para
while True:
    # Aguarda uma conexao do cliente
    conecaoSocket, addr = serverSocket.accept()

    try:
        # Recebe os dados enviados pelo cliente
        message = conecaoSocket.recv(1024).decode()

        # Se a mensagem vier vazia, fecha a ligacao
        if not message:
            conecaoSocket.close()
            continue

        # Divide o pedido HTTP (ex.: GET /index.html HTTP/1.1)
        partes = message.split()

        # Se o pedido for invalido, ignora
        if len(partes) < 2:
            conecaoSocket.close()
            continue

        # Segunda parte do pedido é o nome do ficheiro
        nomeFicheiro = partes[1]

        # Se o cliente pedir "/", servimos o index.html
        if nomeFicheiro == "/":
            nomeFicheiro = "/index.html"

        # Remove a "/" inicial para abrir o ficheiro
        caminho = nomeFicheiro[1:]

        try:
            # Abre o ficheiro solicitado em modo binario
            f = open(caminho, 'rb')
            conteudo = f.read()
            f.close()

            # Monta o cabecalho HTTP 200 OK
            cabecalho = "HTTP/1.1 200 OK\r\n"
            cabecalho += "Content-Type: text/html\r\n"
            cabecalho += "Content-Length: " + str(len(conteudo)) + "\r\n"
            cabecalho += "\r\n"

            # Envia o cabecalho
            conecaoSocket.send(cabecalho.encode())

            # Envia o conteudo da página
            conecaoSocket.send(conteudo)

        except IOError:
            # Caso o ficheiro nao exista → devolve 404
            resposta404 = (
                "HTTP/1.1 404 Not Found\r\n\r\n"
                "<html><body><h1>404 - Ficheiro nao encontrado</h1></body></html>"
            )
            conecaoSocket.send(resposta404.encode())

        # Fecha a conexão com o cliente
        conecaoSocket.close()

    except Exception as e:
        # Mostra qualquer erro no servidor
        print("Erro no servidor:", e)
        conecaoSocket.close()
