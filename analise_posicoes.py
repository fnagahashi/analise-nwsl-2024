from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

pd.set_option('display.max_columns', None)
pd.set_option("display.width", 1000)

pasta_projeto = Path(__file__).resolve().parent
caminho_csv = pasta_projeto/"data"/"2024_nwsl_0525.csv"

df = pd.read_csv(caminho_csv)

df_jogadoras_linha = df[df["position"].notna() & (df["position"] != "GOALKEEPER")].copy()

df_posicoes = (
    df_jogadoras_linha.groupby("position", as_index=False)[
        ["total_scoring_attempts", "on_target_scoring_attempts", "goals"]
    ]
    .sum()
)

print(df_posicoes)

df_posicoes["pontaria_pct"] = (
    df_posicoes["on_target_scoring_attempts"]/df_posicoes["total_scoring_attempts"] * 100
).round(1)

df_posicoes["conversao_pct"] = (
    df_posicoes["goals"]/df_posicoes["total_scoring_attempts"] * 100
).round(1)

print("RESUMO POR POSIÇÃO")
print(df_posicoes.sort_values("pontaria_pct", ascending=False))

ordem_posicoes = ["FORWARD", "MIDFIELDER", "DEFENDER"]
df_plot = (
    df_posicoes.set_index("position")
    .loc[ordem_posicoes]
    .reset_index()
)

x = np.arange(len(df_plot["position"]))
largura = 0.35

caminho_grafico = pasta_projeto/"graficos"/"posicoes_eficiencia.png"

plt.figure(figsize=(9,5))
barras_pontaria = plt.bar(
    x-largura /2,
    df_plot["pontaria_pct"],
    width=largura,
    label = "Pontaria no alvo(%)"
)
barras_conversao = plt.bar(
    x+largura/2,
    df_plot["conversao_pct"],
    width=largura,
    label="Conversão em gol(%)",
)

plt.xticks(x, ["Atacantes (FORWARD)", "Meio-campistas (MIDFIELDER)", "Defensoras(DEFENDERS)"])
plt.ylabel("Percentual (%)")
plt.title("Eficiência Ofensiva por Posição - NWSL 2024")
plt.ylim(0, 65)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.legend()

for barra in barras_pontaria:
    altura = float(barra.get_height())
    plt.text(
        barra.get_x() + barra.get_width() / 2,
        altura + 1.2,
        f"{altura:.1f}%",
        ha="center",
        va="bottom",
        fontsize=8,
    )

for barra in barras_conversao:
    altura = float(barra.get_height())
    plt.text(
        barra.get_x() + barra.get_width() / 2,
        altura + 1.2,
        f"{altura:.1f}%",
        ha="center",
        va="bottom",
        fontsize=8,
    )

plt.tight_layout()
plt.savefig(caminho_grafico, dpi=300)
plt.show()