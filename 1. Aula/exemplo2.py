import pandas as pd

df_vendas = pd.read_excel('vendas_eletronicos.xlsx')
# print(df_vendas)
print(df_vendas.head()) #Ve apenas as 5 primeiras linhas da tabela - CABEÇA

print(f'\nFaturamento Total: R$ {df_vendas['Faturamento Total (R$)'].sum()}')
print(f'Maior Valor Faturado: R$ {df_vendas['Faturamento Total (R$)'].max()}')
print(f'Menor Valor Faturado: R$ {df_vendas['Faturamento Total (R$)'].min()}')
print(f'Média dos Valor Faturados: R$ {df_vendas['Faturamento Total (R$)'].mean():.2f}')
print(f'Total Unidades Vendidas: {df_vendas['Unidades Vendidas'].sum()} unidades')
print(f'Média dos Preços: R$ {df_vendas['Preço por Unidade (R$)'].mean():.2f}')

print(f'\nProdutos vendidos Abaixo da Média:')
media_qtd_vendidos = df_vendas['Unidades Vendidas'].mean()
# print(media_qtd_vendidos)
print(df_vendas[df_vendas['Unidades Vendidas'] < media_qtd_vendidos])
# print(df_vendas[df_vendas['Unidades Vendidas']] < media_qtd_vendidos)

print("\nProduto que mais vendeu")
maior_valor = df_vendas['Faturamento Total (R$)'].max()
print(df_vendas[df_vendas['Faturamento Total (R$)'] == maior_valor][['Produto', 'Faturamento Total (R$)']])