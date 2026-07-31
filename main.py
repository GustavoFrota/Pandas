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

print("-" * 40)
#Selecionando coluna Nome
print(df["Nome"])

print("-" * 40)
#Selecionando mais de uma coluna
print(df[["Nome", "Idade"]])

print("-" * 40)
#Utilizando fillna
dados_2 = {
    "Nome": ["Ana", "João", "Maria", "Pedro"],
    "Idade": [20, None, 22, None],
    "Curso": ["ADS", "SI", None, "CC"]
}

dframe = pd.DataFrame(dados_2)

dframe["Idade"] = dframe["Idade"].fillna(0) #É utilizado para preencher valores ausentes.
print(dframe)

print("-" * 40)
#Removendo linhas duplicadas
dados_3 = {
    "Nome": ["Ana", "João", "Ana", "Maria"],
    "Idade": [20, 22, 20, 21]
}

dtframe = pd.DataFrame(dados_3)
dtframe = dtframe.drop_duplicates(subset=["Nome"], keep="last")
print(dtframe)

print("-" * 40)
#Criando coluna utilizando função
dados_4 = {
    "Idade": [15, 22, 30, 17]
}

def classificar_idade(idade):
    if idade >=18:
        return "Maior de idade"
    else:
        return "Menor de idade"

idade_dataframe = pd.DataFrame(dados_4)
idade_dataframe["Categoria"] = idade_dataframe["Idade"].apply(classificar_idade)
print(idade_dataframe)

print("-" * 40)
#Utilizando .loc
dados_5 = {
    "Produto" : ["Notebook", "Mouse", "Teclado", "Monitor"],
    "Preço" : [3500, 80, 150, 900],
    "Estoque" : [10, 50, 30, 15]
}

locframe = pd.DataFrame(dados_5, index=["P1", "P2", "P3", "P4"])
print(locframe)
print(locframe.loc["P1"])

print("-" * 40)
#Utilizando .iloc
dados_6 = {
    "Nome" : ["Ana", "Bruno", "Carlos"],
    "Idade" : [30, 25, 35],
    "Estado" : ["SP", "RJ", "BH"]
}

ilocframe = pd.DataFrame(dados_6)
print(ilocframe)
print("-" * 40)
print(ilocframe.iloc[1, 0]) #Nome

print("-" * 40)

#Utilizando groupby
dados_7 = {
    "Departamento": ["TI", "TI", "RH", "RH", "Vendas", "Vendas"],
    "Funcionário" : ["Ana", "João", "Maria", "Carlos", "Pedro", "Lucas"],
    "Salário" : [5000, 6000, 4500, 4800, 5500, 7000],
    "Idade": [25, 30, 28, 35, 29, 40]
}

groupframe = pd.DataFrame(dados_7)
Media_Grupo = groupframe.groupby("Departamento")["Salário"].mean()
print(Media_Grupo)
#print(groupframe.groupby("Departamento")["Salário"].mean()) Média por grupo
print("-" * 40)
Soma_Grupo = groupframe.groupby("Departamento")["Salário"].sum()
print(Soma_Grupo)
#print(groupframe.groupby("Departamento")["Salário"].sum()) Soma por grupo