# Lista de livros cadastrados no sistema
livros = ["1984", "Dom Casmurro", "O Pequeno Príncipe", "O Hobbit", "Orgulho e Preconceito"]

# Laço que percorre cada livro na lista
for livro in livros:
    # Verifica se o livro atual é "O Hobbit"
    if livro == "O Hobbit":
        # Exibe a mensagem informando que o livro foi encontrado
        print(f"Livro encontrado: {livro}")
        # Interrompe o laço assim que o livro é encontrado
        break