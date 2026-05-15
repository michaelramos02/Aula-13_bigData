#pip install openpyxl -- para ler planilha do excel
import os 
import pandas as pd

os.system('cls')
df_eletricos = pd.read_excel('vendas_eletronicos.xlsx')


# Primeiros
print(df_eletricos.head(10))


print('\nMaior valor do faturamneto')
print(45 * '=')
#.loc para nome do maior produto
print(df_eletricos.loc[df_eletricos['Faturamento Total (R$)'].idxmax(),'Produto'])
print(df_eletricos['Faturamento Total (R$)'].max()) #max para maximo

print('\nMenor valor do faturamneto')
print(45 * '=')
print(df_eletricos.loc[df_eletricos['Faturamento Total (R$)'].idxmin(),'Produto'])
print(df_eletricos['Faturamento Total (R$)'].min()) #min para minimo

print('\nMédia valor do faturamneto')
print(45 * '=')
print(round(df_eletricos['Preco por Unidade (R$)'].mean(), 0))

print('\nTotal valor do faturamneto')
print(45 * '=')
print(df_eletricos['Unidades Vendidas'].sum()) #sum para somar


print('\nProdutos acima da média')
print(45 * '=')
media = df_eletricos['Faturamento Total (R$)'].mean()
print(df_eletricos[df_eletricos['Faturamento Total (R$)'] >= media])


print('\nProdutos abaixo da média')
print(45 * '=')
media = df_eletricos['Faturamento Total (R$)'].mean()
print(df_eletricos[df_eletricos['Faturamento Total (R$)'] <= media])

# print(df_eletricos.loc[df_eletricos['Faturamento Total (R$)'].idxmax()]) mostra a linha inteira

