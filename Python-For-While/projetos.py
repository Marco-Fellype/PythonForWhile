# Lista de projetos, onde alguns itens podem ser None
projetos = ["website", "jogo", "análise de dados", None, "aplicativo móvel"]

# Laço for para percorrer cada item da lista de projetos
for projeto in projetos:
    # Verifica se o item atual é None
    if projeto is None:
        # Se for None, exibe a mensagem "Projeto ausente"
        print("Projeto ausente")
    else:
        # Se não for None, exibe o nome do projeto
        print(projeto)