from pathlib import Path
import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

pasta_projeto=Path(__file__).resolve().parent
caminho_csv=pasta_projeto/"data"/"2024_nwsl_0525.csv"

df=pd.read_csv(caminho_csv)

df_destaques = df[
    df["position"].isin(["FORWARD", "MIDFIELDER", "DEFENDER"]) & (df["total_scoring_attempts"] >= 5)
].copy()

df_destaques["pontaria_pct"] = ((df_destaques["on_target_scoring_attempts"]/df_destaques["total_scoring_attempts"])*100).round(1)
df_destaques["conversao_pct"] = ((df_destaques["goals"]/df_destaques["total_scoring_attempts"])*100).round(1)

for pos in ["FORWARD", "MIDFIELDER", "DEFENDER"]:
    print(f"\n=== TOP 5 - {pos} (min. 5 finalizações) ===")
    top_pos = (
        df_destaques[df_destaques["position"] == pos]
        .sort_values(["conversao_pct", "goals"], ascending=[False, False])
        .head(5)
    )
    colunas = [
        col for col in [
            "player_name",
            "player",
            "name",
            "team",
            "total_scoring_attempts",
            "on_target_scoring_attempts",
            "goals",
            "pontaria_pct",
            "conversao_pct",
        ]
        if col in top_pos.columns
    ]
    print(top_pos[colunas].to_string(index=False))