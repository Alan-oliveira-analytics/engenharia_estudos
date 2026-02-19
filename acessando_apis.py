import requests
import pandas as pd
from pprint import pprint

nome = 'alexa'
url = f'https://servicodados.ibge.gov.br/api/v2/censos/nomes/{nome}'

#depois do ? são parâmetros de consulta, no caso, sexo=f para filtrar apenas os resultados do sexo feminino

params = {
    'groupBy': 'UF'
}



"""CÓDIGO UNINDO DUAS URLS DIFERENTES DA API DO IBGE 
PARA PEGAR A FREQUÊNCIA DE UM NOME POR ESTADO, USANDO O ID DO ESTADO COMO CHAVE 
PARA CORRESPONDÊNCIA ENTRE AS DUAS URLS"""


def pegar_ids_estados():
    url_estados = 'https://servicodados.ibge.gov.br/api/v1/localidades/estados'
    params = {
        'view': 'nivelado'
    }

    dados_estados = fazer_request(url=url_estados, params=params)

    dict_estado = {}

    for dados in dados_estados:
        id_estado = dados['UF-id']
        nome_estado = dados['UF-nome']
        dict_estado[id_estado] = nome_estado

    return dict_estado


def pegar_freq_nome_por_estado(nome):

    url_nome = f'https://servicodados.ibge.gov.br/api/v2/censos/nomes/{nome}'
    params = {
        'groupBy': 'UF'
    }

    dados_frequencia = fazer_request(url=url_nome, params=params)

    dict_frequencia = {}

    for dados in dados_frequencia:
        id_localidade = int(dados['localidade']) # o outro id de localidade é inteiro, então é necessário converter o id de localidade para inteiro para que seja possível fazer a correspondência com os ids dos estados
        freq_estado = dados['res'][0]['frequencia']
        dict_frequencia[id_localidade] = freq_estado

    return dict_frequencia


def fazer_request(url, params=None):
    try:
        resposta = requests.get(url, params=params)
        resposta.raise_for_status()
    except requests.exceptions.HTTPError as err:
        print(f'Erro no request: {err}')
        resultado = None
    else:
        resultado = resposta.json()
        return resultado


    pprint(resultado)


# print(resposta.request.url)  #exibe a url completa, incluindo os parâmetros de consulta


# funcao principal para chamar todas
def main(nome):
    dict_estados = pegar_ids_estados()
    dict_frequencia = pegar_freq_nome_por_estado(nome)

    print(f'Frequência do nome {nome} por estado:')
    
    dict_final = {}

    for id_estado, freq in dict_frequencia.items():
        nome_estado = dict_estados.get(id_estado, 'Desconhecido')
        dict_final[nome_estado] = freq

    df = pd.DataFrame(list(dict_final.items()), columns=['estado', 'frequencia'])
    return df.sort_values(by='frequencia', ascending=False)

# funcao de segurança para evitar que o código seja executado quando importado como módulo
if __name__ == '__main__':
    main('Luke')

