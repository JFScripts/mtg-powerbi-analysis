# Data Analysis: Magic The Gathering

Power BI dashboard with Python ETL for Magic: The Gathering data analysis.

## Overview
This repository contains a hands-on Business Intelligence project built from scratch. The goal was to apply data modeling and analysis concepts to transform a complex database with over 33,000 unique records into clean and interactive visual insights, using the Magic: The Gathering universe as a foundation for study and logical development.

## Project Architecture
The project was structured with a clear separation of responsibilities:

* **Backend / ETL (Python):** Script dedicated to extracting, cleaning, and formatting raw data from the [MTGJson](https://mtgjson.com/) source.
* **Frontend / BI (Power BI):** Visualization interface where data is modeled and transformed into business intelligence.

## How to Reproduce (Dataset Setup)
To keep the repository fast and avoid GitHub's file size limits, the raw dataset is intentionally excluded from version control via `.gitignore`. If you want to run the Python script and generate the data locally, follow these steps:

1. Download the `AllPrintings.json` file from the [MTGJson Downloads Page](https://mtgjson.com/downloads/all-files/).
2. Create a folder named `raw` in the root of this project.
3. Place the downloaded JSON file inside the new folder (the path should be `raw/AllPrintings.json`).
4. Run the Python script to process the raw file and generate the treated dataset for Power BI.

## Dashboard Features
The `Dashboard Magic The Gathering.pbix` file contains interactive panels that explore different dimensions of the data:

1.  **Global Metrics:** Tracking of unique cards, volume of released sets, and percentage distribution of colors within the game's ecosystem.
2.  **Dispersion and Balancing:** Scatter plots relating Power, Toughness, and Converted Mana Cost (CMC), mapping the efficiency curve of the cards.
3.  **Temporal Analysis:** Tracking the average mana curve and the evolution of combat attributes over the years (1995-2025).
4.  **Legality and Formats:** Matrix detailing the ban status and legality of cards across major competitive formats (Commander, Legacy, Vintage, etc.).

## How to view the results
To facilitate quick access to the interface and visual results without the need to install Power BI Desktop or download heavy files, the complete report has been exported and documented.

> **Check the `Dashboard Magic The Gathering.pdf` file in the root of this repository to view all pages and charts generated in the dashboard.**

## Technologies Used
* **Python:** Data processing, automation, and dataset generation.
* **Power BI:** Data modeling, interface design, and data visualization.
* **Git / GitHub:** Code versioning and documentation.

---

# Análise de Dados: Magic The Gathering

Dashboard em Power BI com ETL em Python para análise de dados de Magic: The Gathering.

## Visão Geral
Este repositório contém um projeto prático de Business Intelligence construído do zero. O objetivo foi aplicar conceitos de modelagem e análise de dados para transformar um banco de dados complexo, com mais de 33 mil registros únicos em insights visuais limpos e interativos, utilizando o universo de Magic: The Gathering como base de estudo e desenvolvimento lógico.

## Arquitetura do Projeto
O projeto foi estruturado com uma clara separação de responsabilidades:

* **Backend / ETL (Python):** Script dedicado à extração, limpeza e formatação dos dados brutos da fonte [MTGJson](https://mtgjson.com/). 
* **Frontend / BI (Power BI):** Interface de visualização onde os dados são modelados e transformados em inteligência de negócio. 

## Como Reproduzir (Setup dos Dados)
Para manter o repositório leve e evitar os limites de tamanho de arquivo do GitHub, o dataset bruto foi intencionalmente excluído do controle de versão via `.gitignore`. Se você quiser rodar o script Python e gerar os dados localmente, siga estes passos:

1. Baixe o arquivo `AllPrintings.json` na [página de downloads do MTGJson](https://mtgjson.com/downloads/all-files/).
2. Crie uma pasta chamada `raw` na raiz deste projeto.
3. Coloque o arquivo JSON baixado dentro da nova pasta (o caminho deve ser `raw/AllPrintings.json`).
4. Execute o script Python para processar o arquivo bruto e gerar o dataset tratado para o Power BI.

## Funcionalidades do Dashboard
O arquivo `Dashboard Magic The Gathering.pbix` contém painéis interativos que exploram diferentes dimensões dos dados:

1.  **Métricas Globais:** Acompanhamento de cartas únicas, volume de edições lançadas e distribuição percentual das cores no ecossistema do jogo.
2.  **Dispersão e Balanceamento:** Gráficos relacionando Poder, Defesa e Custo de Mana Convertido (CMC), mapeando a curva de eficiência das cartas.
3.  **Análise Temporal:** Acompanhamento da curva de mana média e da evolução dos atributos de combate ao longo dos anos (1995-2025).
4.  **Legalidade e Formatos:** Matriz detalhando o status de banimento e legalidade das cartas nos principais formatos competitivos (Commander, Legacy, Vintage, etc.).

## Como visualizar os resultados
Para facilitar o acesso rápido à interface e aos resultados visuais sem a necessidade de instalar o Power BI Desktop ou baixar arquivos pesados, o relatório completo foi exportado e documentado.

> **Consulte o arquivo `Dashboard Magic The Gathering.pdf` na raiz deste repositório para visualizar todas as páginas e gráficos gerados no dashboard.**

## Tecnologias Utilizadas
* **Python:** Tratamento de dados, automação e geração do dataset.
* **Power BI:** Modelagem de dados, design de interface e visualização de dados.
* **Git / GitHub:** Versionamento de código e documentação.