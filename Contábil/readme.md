# 🏛️ Balanço Patrimonial — Exploração Avançada de Matrizes no Power BI

Este repositório apresenta um projeto de **Balanço Patrimonial (2019–2023)** desenvolvido no **Power BI**. O foco principal deste trabalho não foi apenas a exposição contábil, mas sim **explorar ao máximo os recursos, hierarquias e possibilidades de visualização e formatação condicional do visual de Matriz**.

*Projeto desenvolvido por Victor Lima de Oliveira para composição de portfólio referente ao curso "Microsoft Power BI Para Business Intelligence e Data Science" da "data science academy"*

## 🎯 Objetivo do Projeto

Demonstrar como um visual tabular tradicional (Matriz) pode ser transformado em uma ferramenta analítica rica, intuitiva e de alto impacto visual para demonstrações financeiras e contábeis, permitindo leitura rápida de evoluções, proporções e saldos negativos.

## 🛠️ Recursos Explorados na Matriz

* **Hierarquia Multinível (Drill-down / Expandir e Recolher):**
  * Estruturação contábil completa em múltiplos níveis (`Tipo Relatório` → `Ativo / Passivo` → `Circulante / Não Circulante` → `Subgrupos` → `Contas Analíticas`).
  * Utilização dos ícones de expansão (`+` / `-`) para facilitar a navegação entre a visão executiva consolidada e o nível de detalhe de cada conta.

* **Formatação Condicional com Barras de Dados (*Data Bars*):**
  * Aplicação de barras gráficas dentro das próprias células numéricas, transformando a matriz em uma visualização híbrida (tabela + gráfico).
  * Diferenciação visual imediata: **verde** para valores positivos (ex: *Imóveis Para Renda*, *Estoques*) e **vermelho** para valores negativos ou redutores (ex: *Intangível — Marcas e Patentes*).

* **Identidade Visual em Tema Escuro (*Dark Mode*):**
  * Contraste elevado entre fundo escuro, linhas de grade sutis e tipografia branca para reduzir o cansaço visual e destacar os dados numéricos e as barras condicionais.
  * Cabeçalho de colunas limpo destacando os exercícios fiscais (`2019` a `2023`).

* **Gestão de Subtotais e Totais:**
  * Configuração precisa de subtotais por grupo contábil e linha de **Total** geral na base da matriz, garantindo consistência na leitura patrimonial.

## 📊 Visão Geral dos Dados (2019–2023)

O relatório acompanha a evolução patrimonial ao longo de 5 exercícios fiscais:

| Indicador | 2019 | 2020 | 2021 | 2022 | 2023 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Ativo Total** | 900.000,00 | 1.115.100,00 | 1.352.616,30 | 1.487.877,93 | 1.606.908,16 |
| **Passivo Total** | 900.000,00 | 1.115.100,00 | 1.352.616,30 | 1.487.877,93 | 1.606.908,16 |
| **Total Geral** | **1.800.000,00** | **2.230.200,00** | **2.705.232,60** | **2.975.755,86** | **3.213.816,33** |

### Destaques da Estrutura Contábil
* **Ativo Circulante:** Composto por *Disponível* (`Caixa e Equivalentes`), *Estoques* (`Mercadorias Para Revenda`) e *Realizável a Curto Prazo* (`Aplicações Financeiras`).
* **Ativo Não Circulante:** Destaque para o peso do *Imobilizado* (`Imóveis Para Renda`), que salta de `500.000,00` (2019) para `892.726,76` (2023), além do impacto redutor do *Intangível* (`Marcas e Patentes`).
* **Passivo Circulante e Não Circulante:** Acompanhamento de obrigações com *Fornecedores*, *Empréstimos (Curto e Longo Prazo)* e *Impostos a Pagar* (`Simples Nacional`).

## 💻 Tecnologias e Conceitos Aplicados

* **Microsoft Power BI Desktop**
* **Visual de Matriz:** Configuração avançada de layout em níveis, recuo escalonado, estilo e hierarquia de linhas.
* **Formatação Condicional:** Regras baseadas em barras de dados para valores positivos e negativos.
* **Contabilidade & Finanças:** Estruturação de Balanço Patrimonial com equilíbrio entre Ativo e Passivo.

## 📂 Como Visualizar o Relatório

1. Clone o repositório para o seu ambiente local:
   ```bash
   git clone https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git
   ```
2. Abra o arquivo `.pbix` no **Power BI Desktop**.
3. Utilize os botões de expansão (`+` e `-`) na primeira coluna para navegar entre os níveis sintéticos e analíticos do Balanço Patrimonial.