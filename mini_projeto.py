import requests
import pandas as pd
import streamlit as st
import pprint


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



def pegar_freq_nome_por_decada(nome):

    url_nome = f'https://servicodados.ibge.gov.br/api/v2/censos/nomes/{nome}'
    params = {
    }

    dados_decadas = fazer_request(url=url_nome, params=params)

    if not dados_decadas:
        return {}

    dict_decadas = {}

    for dados in dados_decadas[0]['res']:
        decada = dados['periodo']
        quantidade = dados['frequencia']
        dict_decadas[decada] = quantidade 

    return dict_decadas





# funcao principal para chamar todas
def main():
    st.title('Web App Nomes')
    st.write('Dados do IBGE (fonte: https://servicodados.ibge.gov.br/api/v2/censos/nomes)')

    nome = st.text_input('Consulte um nome:')

    if not nome:
        st.stop()

    dict_decadas = pegar_freq_nome_por_decada(nome)

    if not dict_decadas:
        st.warning(f'Nenhum dado encontrado para o nome {nome}')
        st.stop()

    df = pd.DataFrame.from_dict(dict_decadas, orient='index')

    df = df.rename(columns={0: 'Frequência'})
    df.index.rename('Década', inplace=True)

    col1, col2 = st.columns([0.3, 0.7]) # col1 ocupa 30% col2 ocupa 70%
    with col1:
        st.write('Frequência por década')
        st.dataframe(df)
    with col2:
        st.write('Evolução Temporal')
        st.line_chart(df)

# funcao de segurança para evitar que o código seja executado quando importado como módulo
if __name__ == '__main__':
    main()

