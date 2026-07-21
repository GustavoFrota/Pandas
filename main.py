#Importando biblioteca pandas
import pandas as pd
import numpy as np

#Adicionando dados
dados = {
    "Nome": ["Gustavo", "Carlos", "Maria"],
    "Idade": [18, 45, 28],
    "Email": ["gustavo@gmail.com", "carlos@gmail.com", "maria@gmail.com"]
}
#Visualizando dados
df = pd.DataFrame(dados)
print(df)

print("-----------------------------------------")
#Selecionando coluna Nome
print(df["Nome"])

print("-----------------------------------------")
#Selecionando mais de uma coluna
print(df[["Nome", "Idade"]])