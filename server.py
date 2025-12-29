import socket
import json
import time
import uuid

def add(a, b):
    return a + b

def get_time():
    return time.time()

def reverse_string(s):
    return s[::-1]

functions = {
    "add": add,
    "get_time": get_time,
    "reverse_string": reverse_string
}

HOST = '0.0.0.0'
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Server listening on {HOST}:{PORT}")
    while True:
        conn, addr = s.accept()
        with conn:
            print(f"Connected by {addr}")
            data = conn.recv(1024).decode('utf-8')
            if not data:
                continue
            
            try:
                request = json.loads(data)
                method = request['method']
                params = request['params']
                request_id = request['request_id']
                
                
                if method in functions:
                    result = functions[method](**params)
                    response = {
                        "request_id": request_id,
                        "result": result,
                        "status": "OK"
                    }
                else:
                    response = {
                        "request_id": request_id,
                        "result": None,
                        "status": "ERROR: Method not found"
                    }
            except Exception as e:
                response = {
                    "request_id": request_id if 'request_id' in locals() else "unknown",
                    "result": None,
                    "status": f"ERROR: {str(e)}"
                }
            
            conn.sendall(json.dumps(response).encode('utf-8'))
