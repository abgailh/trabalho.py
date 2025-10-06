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


# --- 2. ANÁLISE DA MODA ---
print("\n--- Moda das Colunas Mais Categóricas/Discretas ---")
colunas_para_moda = ['ZN', 'CHAS', 'RAD'] 

for col in colunas_para_moda:
    
    moda = dados[col].mode()
    
    if not moda.empty:
        moda_valor = moda.iloc[0]
        
        frequencia = dados[col].value_counts().get(moda_valor, 0)
        total = dados[col].count()
        percentual = (frequencia / total) * 100

        print(f"\nColuna: {col}")
        print(f"  Moda: {moda_valor}")
        print(f"  Frequência: {frequencia} ocorrências")
        print(f"  Percentual do total: {percentual:.2f}%")
    else:
        print(f"\nColuna: {col} - Não foi possível calcular a moda.")
print("---------------------------------------------------\n")


# ---------------------------------------------------------------------
# --- 4. ANÁLISE DE CORRELAÇÃO E HEATMAP (O NOVO BLOCO) ---
# ---------------------------------------------------------------------

correlacao = dados.corr()

print("\n--- Matriz de Correlação de Pearson ---")
print(correlacao.round(2))

plt.figure(figsize=(12, 10))
sns.heatmap(
    correlacao,
    annot=True,     
    cmap='coolwarm', 
    fmt=".2f",       
    linewidths=.5    
)
plt.title('Matriz de Correlação entre as Colunas', fontsize=16)
plt.show()

# ---------------------------------------------------------------------
# --- 5. VISUALIZAÇÃO DE DISTRIBUIÇÃO (Histogramas e Boxplots) ---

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

