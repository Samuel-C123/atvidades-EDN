import requests
from datetime import datetime

def consultar_cotacao(moeda: str):
    url = f"https://economia.awesomeapi.com.br/json/last/{moeda}-BRL"
    try:
        resposta = requests.get(url)
        resposta.raise_for_status()
        dados = resposta.json()

        chave = f"{moeda.upper()}BRL"
        if chave not in dados:
            print("Moeda não encontrada. Verifique o código informado.")
            return

        info = dados[chave]
        print(f"\nCotação de {moeda.upper()} em relação ao Real:")
        print(f"Valor atual: R$ {float(info['bid']):.2f}")
        print(f"Valor máximo: R$ {float(info['high']):.2f}")
        print(f"Valor mínimo: R$ {float(info['low']):.2f}")
        atualizacao = datetime.fromtimestamp(int(info['timestamp']))
        print(f"Última atualização: {atualizacao.strftime('%d/%m/%Y %H:%M:%S')}")

    except requests.exceptions.RequestException:
        print("Erro na conexão com a API. Tente novamente mais tarde.")

# Interação com o usuário
moeda_digitada = input("Digite o código da moeda (ex: USD, EUR, BTC): ")
consultar_cotacao(moeda_digitada)
