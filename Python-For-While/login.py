# Inicia um loop infinito que continuará até que o cadastro seja realizado com sucesso
while True:
    # Solicita ao usuário que digite seu nome de usuário
    nome_usuario = input("Digite seu nome de usuário: ")
    # Solicita ao usuário que digite sua senha
    senha = input("Digite sua senha: ")

    # Verifica se o nome de usuário tem menos de 5 caracteres
    if len(nome_usuario) < 5:
        # Informa ao usuário que o nome de usuário é inválido
        print("O nome de usuário deve ter pelo menos 5 caracteres.")
        # Retorna ao início do loop para solicitar novamente
        continue

    # Verifica se a senha tem menos de 8 caracteres
    if len(senha) < 8:
        # Informa ao usuário que a senha é inválida
        print("A senha deve ter pelo menos 8 caracteres.")
        # Retorna ao início do loop para solicitar novamente
        continue

    # Se ambos os dados estiverem válidos, exibe mensagem de sucesso
    print("Cadastro realizado com sucesso!")
    # Encerra o loop
    break