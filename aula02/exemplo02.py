import pandas as pd
import os

os.system('cls')

df_custos = pd.read_csv('planilha_de_custos.csv')


print('\nDados Obtidos')
print(100 *'-')
print(df_custos.head(10))

df_custos['Custo Total (R$)'] = (
    round(df_custos['Preco de Compra (R$)'] + 
          (df_custos['Preco de Compra (R$)'] * df_custos['Imposto (%)'] / 100) + 
          df_custos['Frete (R$)'] + 
          df_custos['Taxa Operacional (R$)'], 2)
)

print(df_custos.head(10))
