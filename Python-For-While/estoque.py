# Inicializa a variável estoque com o valor 5, representando a quantidade de livros disponíveis
estoque = 5

# Inicia um loop que continuará enquanto houver estoque disponível
while estoque > 0:
    # Decrementa a quantidade de estoque em 1 a cada venda realizada
    estoque -= 1 
    # Exibe uma mensagem informando que a venda foi realizada e mostra a quantidade restante de estoque
    print(f"Venda realizada! Estoque restante: {estoque}")

# Após o loop, quando o estoque chega a 0, exibe a mensagem informando que o estoque está esgotado
print("Estoque esgotado")