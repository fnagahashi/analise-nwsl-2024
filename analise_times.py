import pandas as pd

df = pd.read_csv("data/2024_nwsl_0525.csv")
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

from pathlib import Path
import matplotlib.pyplot as plt

pasta_projeto = Path(__file__).resolve().parent

# 1. Agrupa por time somando os números absolutos (usamos o df completo para não perder nenhum gol)
df_times = (
    df.groupby("team", as_index=False)[
        ["total_scoring_attempts", "on_target_scoring_attempts", "goals"]
    ]
    .sum()
)

# 2. Calcula a pontaria e a conversão coletiva de cada equipe
df_times["pontaria_pct"] = (
    df_times["on_target_scoring_attempts"] / df_times["total_scoring_attempts"] * 100
).round(1)

df_times["conversao_pct"] = (
    df_times["goals"] / df_times["total_scoring_attempts"] * 100
).round(1)

print("\n--- RESUMO COLETIVO POR TIME ---")
print(df_times.sort_values("goals", ascending=False))

# 3. Gera e salva o segundo gráfico de dispersão
caminho_grafico_times = pasta_projeto / "graficos" / "times_volume_vs_conversao.png"

plt.figure(figsize=(10, 6))
plt.scatter(
    df_times["total_scoring_attempts"],
    df_times["conversao_pct"],
    color="#7B2CBF",
    s=80,
    alpha=0.8,
)

# Como há poucos times (bem menos que 344 jogadoras), dá para rotular todos!
for _, linha in df_times.iterrows():
    plt.annotate(
        linha["team"],
        (linha["total_scoring_attempts"], linha["conversao_pct"]),
        xytext=(6, 4),
        textcoords="offset points",
        fontsize=8,
    )

plt.xlabel("Volume coletivo de finalizações")
plt.ylabel("Taxa de conversão coletiva (%)")
plt.title("Desempenho Coletivo: Volume Ofensivo x Eficiência por Time")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()

plt.savefig(caminho_grafico_times, dpi=300)
plt.show()