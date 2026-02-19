import base64
import requests
import dotenv
import os


# auth_basica
# feita com usuario e senha

usuario = 'meu_usuario'
senha = 'minha_senha'

auth_string = f'{usuario}:{senha}'
auth_bytes = auth_string.encode() # transforma string em bytes, se você printar vai aparecer b'meu_usuario:minha_senha' o b indica que é bytes
auth_base64_bytes = base64.b64encode(auth_bytes) # codifica os bytes em base64
auth_base64_string = auth_base64_bytes.decode() # transforma os bytes codificados em string


print(auth_base64_string)

headers = {
    'Authorization': f'Basic {auth_base64_string}' # o basic indica que é autentica;áo básica
}



# auth bearer

# esse estilo no params é comum da openweather, em outras APIs o token pode ser passado no header, por exemplo: 'Authorization': f'Bearer {token}' ou 'X-API-Key': f'{token}' ou 'Authorization

url = 'https://api.openweathermap.org/data/2.5/weather'

dotenv.load_dotenv() # carrega as variáveis de ambiente do arquivo .env

token = os.getenv('CHAVE_API_OPENWEATHER') # pega o valor da variável de ambiente CHAVE_API_OPENWEATHER, que é a chave da API do OpenWeather

params = {
    'appid': f'{token}', # bearer indica que é autenticação com token
    'q': 'Minas Gerais',
    'units': 'metric' # para receber a temperatura em graus Celsius
}


resposta = requests.get(url=url, params=params)

try :
    resposta.raise_for_status()
except requests.exceptions.HTTPError as err:
    print(f'Erro no request: {err}')
else:
    resultado = resposta.json()
    print(resultado)