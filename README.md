# Volume Ofensivo vs. Eficiência de Conversão — NWSL 2024

Projeto de análise de dados em Python explorando a relação entre **volume de finalizações** e **eficiência de conversão em gols** no futebol feminino (base `2024_nwsl_0525.csv`, com 344 atletas).

## Contexto e Objetivo
Avaliar jogadoras e equipes apenas pelo número total de chutes pode esconder diferenças importantes de precisão e aproveitamento. Este projeto cruza volume ofensivo e conversão para identificar perfis distintos de ataque: quem finaliza muito com baixa conversão, quem é altamente eficiente com volume moderado e como os times se comportam coletivamente.

## Estrutura do Projeto
- `data/2024_nwsl_0525.csv`: base de dados utilizada na análise.
- `graficos/`: gráficos gerados e exportados em alta resolução (`.png`).
- `teste.py`, `analise_times.py`, `desafio.py`, `desafio2.py`: scripts de exploração, limpeza, cálculo de métricas e visualização.

## Metodologia e Métricas
- **Limpeza e recorte individual:** remoção de goleiras (`GOALKEEPER`), tratamento de valores ausentes e filtro de corte mínimo de finalizações para evitar distorções de amostras muito pequenas.
- **Métricas criadas:**
  - `pontaria_pct`: percentual de finalizações que acertam o alvo (`on_target_scoring_attempts / total_scoring_attempts * 100`).
  - `conversao_pct`: percentual de finalizações que viram gol (`goals / total_scoring_attempts * 100`).
  - `gol_por_alvo_pct`: percentual de chutes no alvo convertidos em gol (`goals / on_target_scoring_attempts * 100`).
- **Análise coletiva:** agrupamento por `team` somando os valores absolutos antes de calcular as taxas da equipe.

## Principais Visualizações
<!-- Confira os nomes exatos dos arquivos dentro da pasta graficos/ antes de subir -->

### Eficiência sobre chutes no alvo por equipe
![Times: Chutes no alvo x Conversão das bolas no alvo em gol](graficos/desafio_times_alvo.png)

### Volume ofensivo x Eficiência por time
![Desempenho Coletivo: Volume Ofensivo x Eficiência por Time](graficos/times_volume_vs_conversao.png)

## Principais Achados
- **Volume alto não garante eficiência:** há jogadoras com alto volume de finalizações e baixa taxa de conversão, indicando chutes de menor probabilidade de gol ou necessidade de ajuste na finalização.
- **Precisão faz diferença no recorte coletivo:** comparar volume bruto com conversão e eficiência no alvo ajuda a distinguir equipes que dependem de muita insistência daquelas que aproveitam melhor as chances criadas.

## Ferramentas Utilizadas
- **Python** (`pandas`, `matplotlib`, `pathlib`)
- **PyCharm** e **Git / GitHub**