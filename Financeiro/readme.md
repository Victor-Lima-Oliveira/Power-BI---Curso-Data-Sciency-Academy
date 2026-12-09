# 💰 Dashboard Financeiro & Análise de Receitas e Despesas (Power BI)

Este repositório contém um dashboard interativo desenvolvido no **Power BI** com foco em **Gestão Financeira e Controladoria**. O relatório consolida indicadores de faturamento, estrutura de custos, lucratividade e aplica recursos de Inteligência Artificial (*Principais Segmentos*) para identificar padrões financeiros.

*Projeto desenvolvido por Victor Lima de Oliveira para composição de portfólio referente ao curso "Microsoft Power BI Para Business Intelligence e Data Science" da "data science academy"*

## 📌 Visão Geral do Dashboard

O painel oferece uma visão executiva do balanço financeiro ao longo dos anos (`2019`, `2020` e `2022`), permitindo acompanhar a evolução de receitas e despesas por componente de negócio e avaliar a saúde da margem operacional.

### 📊 Indicadores Principais (KPIs)

* **Total de Receitas:** `R$ 2 Mi` (`R$ 1.920.089,00` detalhados)
* **Total de Despesas:** `R$ 1,15 Mi` (`R$ 1.152.917,00` detalhados)
* **Margem de Lucro:** `39,96%`

---

## 🛠️ Análises & Visuais em Destaque

1. **Demonstrativo Financeiro Matricial (Receitas vs. Despesas):**
   * Tabela hierárquica detalhando a evolução anual (`2019`, `2020`, `2022`) e o total acumulado por conta financeira:
     * **Receitas:** *Vendas, Licenciamento, Aluguéis, Publicidade, Investimentos e Franquias*.
     * **Despesas:** *Administrativo, Tecnologia, Salários, Impostos, Segurança e Marketing*.

2. **Principais Segmentos (Visual de IA):**
   * Recurso analítico nativo do Power BI (*Key Influencers / Top Segments*) configurável para identificar quando é mais provável que o **Valor seja Baixo** (ou Alto).
   * Classifica 7 segmentos distintos de acordo com a **Média de Valor** (variando de `1,43 Mil` a `2,19 Mil`) e o tamanho da população (`36 registros por segmento`).

3. **Total de Despesas por Componente:**
   * Gráfico de linha/área evidenciando o peso de cada centro de custo, acompanhado de uma linha de referência da média geral (`R$ 192.152,83`).
   * **Maiores ofensores:** *Administrativo* (`R$ 462 Mil`), *Tecnologia* (`R$ 277 Mil`) e *Salários* (`R$ 241 Mil`).

4. **Total de Receitas por Componente:**
   * Ranking horizontal destacando as principais fontes de entrada de caixa:
     * **Vendas:** `R$ 1.359,34 Mil` (principal motor de receita)
     * **Licenciamento:** `R$ 232,20 Mil`
     * **Aluguéis:** `R$ 119,18 Mil`
     * **Publicidade:** `R$ 78,98 Mil`
     * **Investimentos:** `R$ 68,80 Mil`
     * **Franquias:** `R$ 61,60 Mil`

---

## 🧠 Insights de Negócio

* **Crescimento Consistente:** Tanto as receitas quanto as despesas apresentaram crescimento contínuo entre 2019 e 2022, mantendo uma **margem de lucro saudável de 39,96%**.
* **Dependência de Vendas:** O componente de **Vendas** representa mais de **70% do faturamento total**, seguido pelo **Licenciamento** como segunda maior fonte de receita.
* **Concentração de Custos:** As despesas **Administrativas**, com **Tecnologia** e **Salários** ficam acima da linha média de gastos (`R$ 192,15 Mil`), representando os principais pontos de atenção para otimização orçamentária.

---

## 💻 Tecnologias Utilizadas

* **Microsoft Power BI Desktop**
* **DAX:** Medidas financeiras para cálculo de Receita Total, Despesa Total, Margem de Lucro (%) e linhas de referência média.
* **Analytics / IA no Power BI:** Uso do visual *Principais Segmentos* para clusterização automática de padrões nos valores financeiros.

## 📂 Como Visualizar o Relatório

1. Clone o repositório para o seu ambiente local:
   ```bash
   git clone https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git
   ```
2. Abra o arquivo `.pbix` no **Power BI Desktop**.