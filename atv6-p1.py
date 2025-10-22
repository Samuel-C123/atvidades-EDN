import random
import string

def gerar_senha(tamanho: int) -> str:
    
    caracteres = string.ascii_letters + string.digits + string.punctuation
    
    
    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return senha


try:
    tamanho = int(input("Digite o tamanho desejado para a senha: "))
    if tamanho < 4:
        print("Recomenda-se uma senha com pelo menos 4 caracteres.")
    else:
        senha_gerada = gerar_senha(tamanho)
        print(f"\nSenha gerada: {senha_gerada}")
except ValueError:
    print("Por favor, digite um número válido para o tamanho.")
