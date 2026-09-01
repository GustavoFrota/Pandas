import pandas as pd

dados = {
    'Nome' : ['Ana', 'Bruno', 'Carlos'],
    'Idade' : [20, 25, 30],
    'Cidade' : ['Fortaleza', 'Recife', 'Salvador']
}

df = pd.DataFrame(dados)

df.to_excel('Clientes.xlsx', index=False)

print('Arquivo Excel criado com sucesso!')