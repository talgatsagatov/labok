import socket
import json
import uuid
import time

SERVER_IP = "54.242.226.154"
SERVER_PORT = 5000

TIMEOUT = 2    
MAX_RETRIES = 3

request = {
    "request_id": str(uuid.uuid4()),
    "method": "add",         
    "params": {
        "a": 5,
        "b": 7
    }
}

attempt = 0
response_received = False

while attempt < MAX_RETRIES and not response_received:
    try:
        attempt += 1
        print(f"Sending request (attempt {attempt})...")

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(TIMEOUT)
            s.connect((SERVER_IP, SERVER_PORT))

            s.sendall(json.dumps(request).encode("utf-8"))

            data = s.recv(1024).decode("utf-8")
            response = json.loads(data)

            print("Response received:")
            print(response)

            response_received = True

    except socket.timeout:
        print("Timeout occurred, retrying...\n")
        time.sleep(1)

    except Exception as e:
        print(f"Error: {e}")
        break

if not response_received:
    print("Request failed after maximum retries.")
