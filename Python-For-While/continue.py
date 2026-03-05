# Lista de livros, onde cada livro é um dicionário com nome e estoque
livros = [
    {"nome": "1984", "estoque": 5},
    {"nome": "Dom Casmurro", "estoque": 0},
    {"nome": "O Pequeno Príncipe", "estoque": 3},
    {"nome": "O Hobbit", "estoque": 0},
    {"nome": "Orgulho e Preconceito", "estoque": 2}
]

# Percorre cada livro na lista de livros
for livro in livros:
    # Verifica se o estoque do livro é igual a 0
    if livro["estoque"] == 0:
        # Se o estoque for 0, ignora este livro e continua para o próximo
        continue
    # Se o estoque for maior que 0, imprime o nome do livro disponível
    print(f"Livro disponível: {livro['nome']}")