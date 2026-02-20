import os

import requests
import dotenv
import pandas as pd
import streamlit as st


def fazer_request(url: str, params: dict) -> list:

    resposta = requests.get(url=url, params=params)

    try :
        resposta.raise_for_status()
    except requests.exceptions.HTTPError as err:
        print(f'Erro no request: {err}')
    else:
        resultado = resposta.json()
        return resultado
    

def pegar_tempo_para_local(local: str):
    dotenv.load_dotenv()

    token = os.getenv('CHAVE_API_OPENWEATHER')
    url = 'https://api.openweathermap.org/data/2.5/weather'

    params = {
        'appid': f'{token}',
        'q': local,
        'units': 'metric',
        'lang': 'pt_br'
    }

    dados_tempo = fazer_request(url=url, params=params)
    return dados_tempo


def main():
    st.title('Web App Tempo')
    st.write('Dados do OpenWeather: https://openweathermap.org/current')

    local = st.text_input('Busque uma cidade:')

    if not local:
        st.stop()

    dados_tempo = pegar_tempo_para_local(local)

    if not dados_tempo:
        st.warning('Não foi possível obter os dados para a cidade informada.')
        st.stop()

    descricao = dados_tempo['weather'][0]['description']
    temperatura = dados_tempo['main']['temp']
    sensacao_termica = dados_tempo['main']['feels_like']
    humidade = dados_tempo['main']['humidity']
    cobertura_de_nuvens = dados_tempo['clouds']['all']

    st.metric(label='Tempo Atual', value=descricao)

    col1, col2 = st.columns(2)

    with col1:
        st.metric(label='Temperatura Atual', value=f'{temperatura} °C')
        st.metric(label='Sensação Térmica', value=f'{sensacao_termica} °C')
    
    with col2:
        st.metric(label='Humidade', value=f'{humidade}%')
        st.metric(label='Cobertura de Nuvens', value=f'{cobertura_de_nuvens}%')







if __name__ == '__main__':
    main()