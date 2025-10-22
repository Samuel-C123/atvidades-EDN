import requests

def consultar_cep(cep: str):
    url = f"https://viacep.com.br/ws/{cep}/json/"
    try:
        resposta = requests.get(url)
        resposta.raise_for_status()
        dados = resposta.json()

        if "erro" in dados:
            print("CEP não encontrado. Verifique se digitou corretamente.")
        else:
            print("Informações do endereço:")
            print(f"Logradouro: {dados.get('logradouro', 'Não disponível')}")
            print(f"Bairro: {dados.get('bairro', 'Não disponível')}")
            print(f"Cidade: {dados.get('localidade', 'Não disponível')}")
            print(f"Estado: {dados.get('uf', 'Não disponível')}")
    except requests.exceptions.RequestException:
        print("Falha na conexão com a API. Tente novamente mais tarde.")


cep_digitado = input("Digite o CEP (somente números): ")
consultar_cep(cep_digitado)
