senha = input("Digite sua senha: ")


tem_tamanho_minimo = len(senha) >= 8


tem_numero = any(char.isdigit() for char in senha)


if tem_tamanho_minimo and tem_numero:
    print("Senha válida: atende aos critérios de segurança.")
else:
    print("Senha inválida: não atende aos critérios.")
    if not tem_tamanho_minimo:
        print("- Deve ter pelo menos 8 caracteres.")
    if not tem_numero:
        print("- Deve conter pelo menos um número.")
