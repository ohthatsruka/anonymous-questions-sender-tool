import requests
import time
import uuid

url = 'https://ngl.link/api/submit'


headers = {
    'Accept': 'application/json, text/javascript, */*; q=0.01',
    'Content-Type': 'application/json',
    'Origin': 'https://ngl.link',
    'Referer': 'https://ngl.link/holaaa',
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
    'X-Requested-With': 'XMLHttpRequest'
}
session = requests.Session()
session.headers.update(headers)

# payload

data = {
    "username": "cambiaelusernamenabo", 
    "question": "coded by ruka071", # Taken from 'question=asd' (or change to "coded by ruka071\n")
    "deviceId":str(uuid.uuid4()),
    "topic": 1
}

# numero de mensajes q se mandan
num_messages = 67
mensajes = 1

for _ in range(num_messages):
    try:
        response = session.post(url, json=data)

        if response.status_code == 200:
            print(f"Mensaje numero {mensajes} mandado.")
            mensajes += 1
        else:
            print("Hubo un error al mandar el mensaje.")
            print(response.text)
    
    except Exception as e:
        print(f"Error {e}")
    
    time.sleep(1) #retraso ente mensajes
