import pandas as pd

df = pd.read_csv("data/2024_nwsl_0525.csv")
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

print("\n--- POSIÇÕES NA BASE ---")
print(df["position"].value_counts(dropna=False))

colunas_ofensivas = [
    "player_name",
    "team",
    "position",
    "minutes_played",
    "total_scoring_attempts",
    "on_target_scoring_attempts",
    "goals",
    "assists",
]

print(df[colunas_ofensivas].head(10))

df_linha = df[df["position"] != "GOALKEEPER"]

colunas_alvo = [
    "minutes_played",
    "total_scoring_attempts",
    "on_target_scoring_attempts",
    "goals",
]

print("\n--- RESUMO SEM GOLEIRAS ---")
print(df_linha[colunas_alvo].describe())

top_volume = df_linha.sort_values("total_scoring_attempts", ascending=False)

print("\n--- TOP 10 EM FINALIZAÇÕES ---")
print(
    top_volume[
        [
            "player_name",
            "team",
            "position",
            "minutes_played",
            "total_scoring_attempts",
            "on_target_scoring_attempts",
            "goals",
        ]
    ].head(10)
)

df_finalizadoras = df_linha[df_linha["total_scoring_attempts"] >= 5].copy()

df_finalizadoras["pontaria_pct"] = (
    df_finalizadoras["on_target_scoring_attempts"]
    / df_finalizadoras["total_scoring_attempts"]
    * 100
).round(1)

df_finalizadoras["conversao_pct"] = (
    df_finalizadoras["goals"]
    / df_finalizadoras["total_scoring_attempts"]
    * 100
).round(1)

print("\n--- TOP 10 MAIOR CONVERSÃO (MÍN. 5 CHUTES) ---")
print(
    df_finalizadoras.sort_values("conversao_pct", ascending=False)[
        [
            "player_name",
            "team",
            "position",
            "total_scoring_attempts",
            "on_target_scoring_attempts",
            "goals",
            "pontaria_pct",
            "conversao_pct",
        ]
    ].head(10)
)

from pathlib import Path
import matplotlib.pyplot as plt

pasta_projeto = Path(__file__).resolve().parent
caminho_grafico = pasta_projeto / "graficos" / "jogadoras_volume_vs_conversao.png"

plt.figure(figsize=(8, 5))
plt.scatter(
    df_finalizadoras["total_scoring_attempts"],
    df_finalizadoras["conversao_pct"],
    alpha=0.7,
)

top_volume = df_finalizadoras.nlargest(3, "total_scoring_attempts")
top_eficiencia = df_finalizadoras.nlargest(3, "conversao_pct")
destaques = pd.concat([top_volume, top_eficiencia]).drop_duplicates()

for _, linha in destaques.iterrows():
    plt.annotate(
        linha["player_name"],
        (linha["total_scoring_attempts"], linha["conversao_pct"]),
        xytext=(6, 4),
        textcoords="offset points",
        fontsize=8,
    )

plt.xlabel("Volume de finalizações (total_scoring_attempts)")
plt.ylabel("Taxa de conversão (%)")
plt.title("Volume ofensivo x Eficiência de conversão (mín. 5 chutes)")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(caminho_grafico, dpi=300)
plt.show()