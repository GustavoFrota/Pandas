import pandas as pd

dados = {
    'Nome' : ['Ana', 'Bruno', 'Carlos'],
    'Idade' : [20, 25, 30],
    'Cidade' : ['Fortaleza', 'Recife', 'Salvador']
}

df = pd.DataFrame(dados)
print(df)