# 📈 Dashboard de Análise de Ações Brasileiras — B3 (Python + Power BI)

Este projeto apresenta um dashboard interativo desenvolvido no **Power BI** para acompanhar o desempenho, a volatilidade e o volume de negociação de **6 ações brasileiras listadas na B3**.

Diferente da base de dados de exemplo do curso, **este projeto utiliza dados reais do mercado financeiro**, extraídos, tratados e estruturados de forma automatizada através de um script em **Python** (disponibilizado separadamente neste repositório).

*Projeto desenvolvido por Victor Lima de Oliveira para composição de portfólio referente ao curso "Microsoft Power BI Para Business Intelligence e Data Science" da "data science academy"*

---

## 🎯 Empresas Analisadas (B3)

O portfólio monitorado abrange ativos de diferentes setores da economia brasileira, no período histórico de **1 ano** (frequência diária, de dezembro/2025 a dezembro/2026):

| Ticker | Setor de Atuação (Referência) |
| :--- | :--- |
| **ALLD3** | Varejo / Distribuição de Tecnologia |
| **CMIG4** | Energia Elétrica |
| **ITSA4** | Holding Financeira |
| **KLBN4** | Papel e Celulose |
| **NATU3** | Cosméticos e Bens de Consumo |
| **TRIS3** | Construção Civil / Incorporação |

---

## 🐍 Pipeline de Coleta e Tratamento de Dados (Python)

Os dados não foram baixados manualmente. Foi desenvolvido um script em **Python** (anexado à parte no repositório) que executa todo o processo de ETL (*Extract, Transform, Load*) antes de alimentar o Power BI:

* **Extração (`yfinance`):** Consulta automática do histórico diário de 1 ano para os tickers com sufixo `.SA` (`TRIS3.SA`, `ALLD3.SA`, `KLBN4.SA`, `CMIG4.SA`, `ITSA4.SA`, `NATU3.SA`).
* **Transformação e Limpeza (`pandas`):**
  * Remoção de registros nulos na coluna de fechamento (`Close`).
  * Padronização dos nomes das colunas (`Empresa`, `Data`, `Close`, `Volume`, `Open`, `High`, `Low`).
  * Remoção do sufixo `.SA` dos tickers e consolidação de todas as empresas em uma única tabela ordenada por ativo e data.
* **Carga e Formatação (`openpyxl`):** Exportação para o arquivo `historico_acoes.xlsx` (aba `Historico`) já com cabeçalhos congelados, filtros ativados, largura de colunas ajustada e formatação monetária brasileira (`"R$" #,##0.00`) e de data (`DD/MM/YYYY`).

---

## 📊 Estrutura e Visuais do Dashboard

* **Filtros Interativos (Segmentadores):**
  * Seleção dinâmica por **Mês** (dropdown).
  * Botões em grade para seleção rápida por **Empresa** (`ALLD3`, `CMIG4`, `ITSA4`, `KLBN4`, `NATU3`, `TRIS3`).
* **Narrativa Inteligente (*Smart Narrative*):** Resumo textual dinâmico gerado por IA no Power BI, destacando automaticamente variações percentuais, tendências de queda/alta e os períodos mais críticos do volume de negociação.
* **Volume Total ao Longo do Tempo (Gráfico de Área):** Evolução diária do volume financeiro negociado, evidenciando picos de liquidez (como o pico próximo a **250 Mi** entre outubro e novembro de 2026).
* **Variação da Média de Fechamento MoM% (Gráfico de Área Empilhada/Linhas):** Análise comparativa mês a mês (*Month-over-Month*) da variação percentual do preço de fechamento de cada empresa, permitindo identificar rapidamente meses de forte volatilidade (como maio e novembro).
* **Tabela de Valores Médios por Mês:** Consolidação executiva apresentando médias mensais de **Abertura (`Open`)**, **Máxima (`High`)**, **Mínima (`Low`)**, **Fechamento (`Close`)** e **Volume**, encerrando com a linha de médias gerais do período (`Open`: 8,04 | `High`: 8,14 | `Low`: 7,91 | `Close`: 8,03 | `Volume`: 10.409.214,49).

---

## 💻 Tecnologias Utilizadas

* **Python:** `yfinance`, `pandas`, `openpyxl` (Extração, limpeza e exportação automatizada para Excel).
* **Microsoft Power BI Desktop:** Modelagem, métricas de variação *Month-over-Month* (MoM%), Narrativa Inteligente e Design de Interface.
* **Excel (`.xlsx`):** Camada intermediária estruturada e formatada.

---

## 📂 Como Reproduzir o Projeto

1. Clone o repositório:
   ```bash
   git clone https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git
   ```
2. Instale as dependências do Python e execute o script de coleta para gerar a base atualizada:
   ```bash
   pip install yfinance pandas openpyxl
   python seu_script_coleta.py
   ```
3. Abra o arquivo `.pbix` no **Power BI Desktop**, aponte a fonte de dados para o arquivo `historico_acoes.xlsx` gerado e clique em **Atualizar**.