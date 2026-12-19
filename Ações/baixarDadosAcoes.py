
from tkinter import N

import yfinance as yf
import pandas as pd
import sys
from datetime import datetime


# Empresas que queremos consultar
empresas = [
    "TRIS3.SA",
    "ALLD3.SA",
    "KLBN4.SA",
    "CMIG4.SA",
    "ITSA4.SA",
    "NATU3.SA"
]

# Baixar histórico de 1 ano, com frequência diária
dados = yf.download(
    tickers=empresas,
    period="1y",
    interval="1d",
    auto_adjust=False,
    group_by="ticker",
    progress=True,
    threads=True,
    multi_level_index=True
)

# Organizar os dados
lista_dados = []

for empresa in empresas:
    if dados is None or dados.empty:
        print("Nenhum dado encontrado.")
        sys.exit()

    try:
        df = dados[empresa].copy()

        if df.empty or "Close" not in df.columns:
            print(f"Sem dados para {empresa}")
            continue

        # Remover linhas sem informações de fechamento
        df = df.dropna(subset=["Close"])

        # Criar coluna com o ticker
        df["Empresa"] = empresa.replace(".SA", "")

        # Transformar a data do índice em coluna
        df = df.reset_index()

        # Selecionar e organizar as colunas
        df = df[
            ["Empresa", "Date", "Close",
             "Volume", "Open", "High", "Low"]
        ]

        df = df.rename(columns={"Date": "Data"})

        lista_dados.append(df)

        print(f"{empresa}: {len(df)} registros baixados")

    except Exception as erro:
        print(f"Erro ao baixar {empresa}: {erro}")

# Consolidar todas as empresas
if lista_dados:

    resultado = pd.concat(lista_dados, ignore_index=True)

    # Ordenar por empresa e data
    resultado = resultado.sort_values(
        by=["Empresa", "Data"]
    )

   
    # Gerar arquivo Excel
    nome_arquivo = "historico_acoes.xlsx"

    with pd.ExcelWriter(
        nome_arquivo,
        engine="openpyxl",
        datetime_format="DD/MM/YYYY"
    ) as writer:

        resultado.to_excel(
            writer,
            sheet_name="Historico",
            index=False
        )

        worksheet = writer.sheets["Historico"]

        # Congelar cabeçalho e ativar filtros
        worksheet.freeze_panes = "A2"
        worksheet.auto_filter.ref = worksheet.dimensions

        # Formatação das colunas
        for coluna in worksheet.columns:
            largura = max(
                len(str(celula.value or ""))
                for celula in coluna
            )
            worksheet.column_dimensions[
                coluna[0].column_letter
            ].width = min(largura + 3, 20)

        # Formato de data
        for cell in worksheet["B"][1:]:
            cell.number_format = "DD/MM/YYYY"

        # Formato monetário brasileiro
        for coluna in ["C", "E", "F", "G"]:
            for cell in worksheet[coluna][1:]:
                cell.number_format = '"R$" #,##0.00'

    print(f"\nArquivo gerado: {nome_arquivo}")
    print(f"Total de registros: {len(resultado)}")

else:
    print("Nenhum dado foi encontrado.")
