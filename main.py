import pandas as pd
import numpy as np

dados = {
    "Nome": ["Gustavo", "Carlos", "Maria"],
    "Idade": [18, 45, 28],
    "Email": ["gustavo@gmail.com", "carlos@gmail.com", "maria@gmail.com"]
}

df = pd.DataFrame(dados)
print(df)