import socket
import json
socket = socket.socket()
socket.bind(('127.0.0.1',5000))
socket.listen()
print('server is listening')
connection ,address = socket.accept()
request = connection.recv(1024)
request = request.decode()
def parse_code(raw):
    head , seperator, body = raw.partition('\r\n\r\n')
    head = head.split('\r\n')
    method , path , version = head[0].split()
    header = {}
    for i in head[1:]:
        name , seperator,value = i.partition(':')
        header[name.strip().lower()] = value.lower()
    body = json.loads(body)
    return head , header , body , path
head , header , body , path = parse_code(request)

    