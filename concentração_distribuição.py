#Autor: abgail
#Data: 04/10/20025

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')


dados = pd.read_csv('HousingData.csv', sep=',')

nomes_colunas = ['CRIM', 'ZN', 'INDUS', 'CHAS', 'NOX', 'RM', 'AGE', 'DIS', 'RAD', 'TAX', 'PTRATIO', 'B', 'LSTAT', 'MEDV']
dados.columns = nomes_colunas

print("--- Estatísticas Descritivas (Concentração e Dispersão) ---")
print(dados.describe().T)

dados.hist(figsize=(15, 10), bins=20)
plt.tight_layout() 
plt.suptitle('Distribuição das Colunas (Histogramas)', y=1.02, fontsize=16)
plt.show()

plt.figure(figsize=(15, 10))

for i, col in enumerate(nomes_colunas): 
    plt.subplot(4, 4, i + 1) 
    sns.boxplot(y=dados[col])
    plt.title(col)

plt.tight_layout()
plt.suptitle('Distribuição e Concentração (Boxplots)', y=1.02, fontsize=16)
plt.show()