import pandas as pd 
from sklearn.cluster import KMeans 
from sklearn.preprocessing import StandardScaler
from sympy import false 

df_dsa = pd.read_csv('dados_clientes.csv')

padronizador = StandardScaler()

dados_padronizados = padronizador.fit_transform(df_dsa[['idade', 'renda_anual', 'pontuacao_gastos']])

k = 3
kmeans = KMeans(n_clusters = k)
kmeans.fit(dados_padronizados)
df_dsa['cluster'] = kmeans.labels_

df_dsa.to_csv('segmentos.csv', index = False)
