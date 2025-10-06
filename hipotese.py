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

r_rm, p_rm = stats.pearsonr(dados['RM'], dados['MEDV'])

print("--- Teste de Hipótese 1: RM vs MEDV ---")
print(f"Valor da Correlação (r): {r_rm:.3f} (Direção: Positiva, Força: Forte)")
print(f"P-valor: {p_rm:.10f}") 

if p_rm < 0.05:
    print("Confirmação: Rejeitamos H₀. A correlação é estatisticamente significativa.")
else:
    print("Confirmação: Falhamos em rejeitar H₀. A correlação não é significativa.")

   # Teste de Hipótese 2: LSTAT vs MEDV
r_lstat, p_lstat = stats.pearsonr(dados['LSTAT'], dados['MEDV'])

print("\n--- Teste de Hipótese 2: LSTAT vs MEDV ---")
print(f"Valor da Correlação (r): {r_lstat:.3f} (Direção: Negativa, Força: Muito Forte)")
print(f"P-valor: {p_lstat:.10f}") 

if p_lstat < 0.05:
    print("Confirmação: Rejeitamos H₀. A correlação é estatisticamente significativa.")
else:
    print("Confirmação: Falhamos em rejeitar H₀. A correlação não é significativa.")

    

plt.figure(figsize=(12, 5))


plt.subplot(1, 2, 1)
sns.regplot(x='RM', y='MEDV', data=dados, scatter_kws={'alpha':0.6}, line_kws={'color':'red'}) 
plt.title(f'H1: RM vs MEDV (r = {r_rm:.2f})', fontsize=14)
plt.xlabel('Número Médio de Quartos (RM)')
plt.ylabel('Preço do Imóvel (MEDV)')

# Scatterplot para H2 (LSTAT vs MEDV)
plt.subplot(1, 2, 2)
sns.regplot(x='LSTAT', y='MEDV', data=dados, scatter_kws={'alpha':0.6}, line_kws={'color':'red'})
plt.title(f'H2: LSTAT vs MEDV (r = {r_lstat:.2f})', fontsize=14)
plt.xlabel('% Status Inferior da População (LSTAT)')
plt.ylabel('Preço do Imóvel (MEDV)')

plt.tight_layout()
plt.suptitle('Confirmação Gráfica das Hipóteses de Correlação', y=1.05, fontsize=16)
plt.savefig('graficos_hipoteses_comparativas.png')
plt.show()
plt.close()