import socket
from io import BytesIO

HOST, PORT = '', 8888

listen_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
listen_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
listen_socket.bind((HOST, PORT))
listen_socket.listen(1)
print(f'Serving HTTP on port {PORT} ...')
while True:
    client_connection, client_address = listen_socket.accept()
    request_data = client_connection.recv(1024)
    print(request_data.decode('utf-8'))
    
    http_res = BytesIO()
    http_res.write(b'HTTP/1.1 200 OK \r\n')
    http_res.write(b'Content-Type: text/html; charset=utf-8\r\n')
    http_res.write(b'\r\n')  # Blank line separates headers from body
    http_res.write(b'Hello World !\r\n')

    # Get all bytes from the buffer
    response = http_res.getvalue()

    client_connection.sendall(response)
    client_connection.close()