import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

df = pd.read_csv("data/2024_nwsl_0525.csv")
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

pasta_projeto = Path(__file__).resolve().parent

df_sem_goleiras = df[df["position"] != "GOALKEEPER"]

df_sem_goleiras = df_sem_goleiras[df_sem_goleiras["on_target_scoring_attempts"] >= 3].copy()
print(df_sem_goleiras.head())

df_sem_goleiras["eficiencia_alvo_pct"] = ((df_sem_goleiras["goals"]/df_sem_goleiras["on_target_scoring_attempts"])*100).round(1)
print(
    df_sem_goleiras.sort_values("eficiencia_alvo_pct", ascending=False)[
        [
            "player_name",
            "position",
            "team",
            "on_target_scoring_attempts",
            "goals",
            "eficiencia_alvo_pct"
        ]
    ].head()
)
caminho_grafico = pasta_projeto / "graficos" / "desafio_alvo_vs_gol.png"

plt.figure(figsize=(10, 10))
plt.scatter(
    df_sem_goleiras["on_target_scoring_attempts"],
    df_sem_goleiras["eficiencia_alvo_pct"],
    alpha=0.7,
)

top_eficiencia = df_sem_goleiras.nlargest(1, "eficiencia_alvo_pct")
for _, linha in top_eficiencia.iterrows():
    plt.annotate(
        linha["player_name"],
        (linha["on_target_scoring_attempts"], linha["eficiencia_alvo_pct"]),
        xytext=(6, 4),
        textcoords="offset points",
        fontsize=8,
    )

plt.savefig(caminho_grafico, dpi=300)
plt.show()
