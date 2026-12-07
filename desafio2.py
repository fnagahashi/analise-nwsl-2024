import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

df = pd.read_csv("data/2024_nwsl_0525.csv")
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

pasta_projeto = Path(__file__).resolve().parent

# 1. Agrupa por time somando os números absolutos (usamos o df completo para não perder nenhum gol)
df_alvo_times = (
    df.groupby("team", as_index=False)[
        ["on_target_scoring_attempts", "goals"]
    ]
    .sum()
)

df_alvo_times["gol_por_alvo_pct"] = ((df_alvo_times["goals"]/df_alvo_times["on_target_scoring_attempts"])*100).round(1)

df_alvo_times.sort_values("gol_por_alvo_pct", ascending=False)
print(df_alvo_times.nlargest(5, "gol_por_alvo_pct"))

caminho_grafico = pasta_projeto / "graficos" / "desafio_times_alvo.png"

plt.figure(figsize=(8, 5))
plt.scatter(
    df_alvo_times["on_target_scoring_attempts"],
    df_alvo_times["gol_por_alvo_pct"],
)

for _, linha in df_alvo_times.iterrows():
    plt.annotate(
        linha["team"],
        (linha["on_target_scoring_attempts"], linha["gol_por_alvo_pct"]),
        xytext=(6, 4),
        textcoords="offset points",
        fontsize=8,
    )

plt.xlabel("Chutes no alvo (on_target_scoring_attempts)")
plt.ylabel("Eficiência sobre chutes no alvo (%)")
plt.title("Times: Chutes no alvo x Conversão das bolas no alvo em gol")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()

plt.savefig(caminho_grafico, dpi=300)
plt.show()