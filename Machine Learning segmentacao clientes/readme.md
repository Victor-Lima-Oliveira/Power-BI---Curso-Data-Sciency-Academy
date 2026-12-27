# 🎯 Segmentação de Clientes — Machine Learning (K-Means) + Power BI

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)

Este projeto apresenta uma solução completa de **Data Science e Business Intelligence** voltada para a **segmentação de clientes**. Utilizando um algoritmo de aprendizagem não supervisionada (**K-Means**) em Python, os clientes foram agrupados em perfis distintos com base em seu comportamento demográfico e financeiro, e os resultados foram disponibilizados em um dashboard interativo no **Power BI**.

---

## 🤖 Pipeline de Machine Learning (Python)

A clusterização foi realizada em um script Python com a biblioteca `scikit-learn`, seguindo as seguintes etapas:

1. **Leitura dos Dados:** Importação da base `dados_clientes.csv` utilizando `pandas`.
2. **Padronização (`StandardScaler`):** Como o K-Means é baseado em distância euclidiana, as variáveis numéricas `idade`, `renda_anual` e `pontuacao_gastos` foram padronizadas para a mesma escala (média $0$ e desvio padrão $1$).
3. **Treinamento do Modelo (`KMeans`):** Aplicação do algoritmo com $k = 3$ clusters para agrupar os clientes com características semelhantes.
4. **Exportação:** Adição da coluna `cluster` ao conjunto de dados e exportação do arquivo final `segmentos.csv` para consumo no Power BI.

> 💡 *O script Python completo encontra-se anexado ao repositório.*

---

## 📊 Indicadores Gerais (KPIs)

A análise contempla uma base total de **500 clientes**:

* **Total de Clientes:** `500`
* **Média de Renda Anual:** `R$ 81.557,17`
* **Média de Idade:** `44,73 anos`
* **Média de Pontuação de Gastos:** `48,51`

---

## 👥 Perfil dos Segmentos (Clusters)

O algoritmo identificou **3 grupos principais** com características bem definidas:

| Cluster | Total de Clientes | Média de Idade | Média de Renda Anual | Média de Pontuação de Gastos | Perfil Resumido |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **0** | 146 | 54 anos | R$ 120 Mil | 47 | **Alta Renda / Sênior:** Clientes mais maduros, com o maior poder aquisitivo e gastos moderados. |
| **1** | 187 | 53 anos | R$ 52 Mil | 54 | **Maior Engajamento / Renda Moderada:** Maior grupo da base, com a maior pontuação média de gastos. |
| **2** | 167 | 27 anos | R$ 82 Mil | 43 | **Jovens de Renda Média-Alta:** Público mais jovem, com boa renda anual e perfil de gasto mais conservador. |

---

## 📈 Estrutura do Dashboard (Power BI)

* **Cartões de KPIs:** Resumo rápido com as médias globais e o volume total da base.
* **Média de Pontuação de Gastos por Segmento:** Gráfico de barras horizontais destacando o Cluster 1 como o mais propenso ao consumo (`54`).
* **Média de Idade por Segmento:** Gráfico de rosca evidenciando a separação etária entre os grupos (Clusters 0 e 1 acima de 50 anos vs. Cluster 2 com 27 anos).
* **Média de Renda Anual por Segmento:** Gráfico de barras evidenciando o alto poder aquisitivo do Cluster 0 (`R$ 120 Mil`).
* **Total de Clientes por Segmento:** Gráfico de cascata mostrando a distribuição equilibrada dos 500 clientes entre os 3 clusters.

---

## 💻 Tecnologias Utilizadas

* **Python:** `pandas`, `scikit-learn` (`StandardScaler`, `KMeans`)
* **Microsoft Power BI Desktop:** Modelagem e visualização de dados

---

## 📂 Como Reproduzir

1. Clone o repositório:
   ```bash
   git clone https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git
   ```
2. Instale as dependências:
   ```bash
   pip install pandas scikit-learn
   ```
3. Execute o script Python para gerar o arquivo `segmentos.csv`.
4. Abra o arquivo `.pbix` no **Power BI Desktop** e atualize a fonte de dados.