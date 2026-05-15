import pandas as pd
import os

os.system('cls')

df_roupas = pd.read_excel('vendas_roupas.xlsx')

print(df_roupas)

print('\nQuantidade total de peças vendidas: ')
print(df_roupas['Unidades Vendidas'].sum())

print('\nMédia total de produtos vendidos: ')
print(round(df_roupas['Unidades Vendidas'].mean(), 0))

print('\nProdutos com maior faturamento: ')
print(df_roupas.loc[df_roupas['Faturamento Total (R$)'].idxmax(), 'Produto'])
print(df_roupas['Faturamento Total (R$)'].max())

print('\nProdutos com menor faturamento: ')
print(df_roupas.loc[df_roupas['Faturamento Total (R$)'].idxmin(), 'Produto'])
print(df_roupas['Faturamento Total (R$)'].min())

print('\nProdutos com nível de satisfação baixo: ')
print(df_roupas[df_roupas['Satisfação'] == 'Baixo'] )


print('\nProdutos com faturamento acima da média: ')
media = df_roupas['Faturamento Total (R$)'].mean()
print(df_roupas.loc[df_roupas['Faturamento Total (R$)'] >= media])
