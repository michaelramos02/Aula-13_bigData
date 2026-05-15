import pandas as pd

# --- Série (Series) ---
# Uma única dimensão com índices (nomes)
notas = pd.Series([8.5, 7.0, 9.2], index=['Ana', 'Bruno', 'Carla'])
print("--- Série ---")
print(notas)

# --- DataFrame ---
# Duas dimensões (tabela)
dados = {
    'Nome': ['Ana', 'Bruno', 'Carla'],
    'Nota': [8.5, 7.0, 9.2],
    'Aprovado': [True, False, True]
}
df = pd.DataFrame(dados)
print("\n--- DataFrame ---")
print(df)
