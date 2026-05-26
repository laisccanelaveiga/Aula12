import pandas as pd

categoria = ['Literatura Brasileira', 'Literatura Estrangeira', 'Ciências', 'Matemática', 'História']
estoque = [12, 9, 18, 14, 20]
emprestado = [4, 2, 7, 5, 6]

estoque_total = pd.Series(estoque, index=categoria)
livros_emprestados = pd.Series(emprestado, index=categoria)
disponiveis = estoque_total - livros_emprestados

disponiveis['Filosofia'] = 0

print("\nQuantidade Disponível para Empréstimo")
print(disponiveis)
print("\nQuantidade Disponível Acima de 10")
print(disponiveis[disponiveis > 10])