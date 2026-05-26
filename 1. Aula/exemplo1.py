import pandas as pd

produtos = ['Notebook', 'Smartphone', 'Tablet', 'Smartwatch', 'Camera', 'Notebook']
lista_estoque = [16, 26, 19, 13, 25, 9]

print(produtos)
print(lista_estoque)

serie_pandas = pd.Series(lista_estoque) #Transforma a lista em uma estrutura de coluna com índice
print(serie_pandas)
print(serie_pandas[0])
print(serie_pandas[[1, 3]])
print(serie_pandas + 20) #soma 20 a cada valor da lista
print(serie_pandas > 15) #pega todos os números maiores que 15 - RESPOSTA EM BOOLEANO
print(serie_pandas[serie_pandas> 15]) #lista somente os valores maiores que 15

print('\nSéries com Índices Personalizados')
estoque = pd.Series(lista_estoque, index=produtos)

print('\nSérie       Estoque de Produtos')
print(estoque)

print('\nQuantidade de Notebooks')
print(estoque['Notebook'])

print('\nMúltiplos Valores')
print(estoque[['Notebook','Camera']])

print('\nApenas Valores')
print(estoque[['Notebook','Camera']].values)

print('\nSuporte a Valores Nulos')
estoque['Headphone'] = None
print(estoque)

print('\nSuporte na Operação Matemática c/ Nulos')
print('Aumentando os valores em 5')
print(estoque + 5)

lista_precos = [3500, 2500, 1200, 900, 1500, 2600]
precos = pd.Series(lista_precos, index=produtos)

print('\nPreços')
print(precos)

print('\nValor Total por Produto')
print(precos * estoque)

print('\nValor Acima de 25')
print(estoque[estoque > 20])