from socket import *
import sys  # Para ler argumentos da linha de comando

# Argumentos: IP do servidor, porta e página
servidor = sys.argv[1]
porta = int(sys.argv[2])
pagina = sys.argv[3]

# Cria socket TCP
clienteSocket = socket(AF_INET, SOCK_STREAM)
clienteSocket.connect((servidor, porta))

# Cria a requisição HTTP (compatível com Python 3.4)
requisao = "GET " + pagina + " HTTP/1.1\r\nHost: " + servidor + "\r\n\r\n"
clienteSocket.send(requisao.encode())

# Recebe até 4096 bytes de resposta
resposta = clienteSocket.recv(4096)
print(resposta.decode())

# Fecha conexão
clienteSocket.close()
