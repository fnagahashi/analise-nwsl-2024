import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt


pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

pasta_projeto = Path(__file__).resolve().parent
caminho_csv=pasta_projeto/"data"/"2024_nwsl_0525.csv"

df = pd.read_csv(caminho_csv)
print(df)

df_orlando_pride = df[(df["team"].astype(str).str.contains("Orlando", case=False, na=False))].copy()
df_orlando_pride = df_orlando_pride.sort_values("games_played", ascending=False)
print(df_orlando_pride)
