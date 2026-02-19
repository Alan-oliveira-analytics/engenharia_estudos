import requests

url = 'https://httpsbin.org/get'

resposta = requests.get(url)

try:
    resposta.raise_for_status()  # Levanta um erro se a resposta não for 200 OK
except requests.HTTPError as e:
    print(f'Erro HTTP: {e}')
else:
    print('Requisição bem-sucedida!')
    print(resposta.text)
    

