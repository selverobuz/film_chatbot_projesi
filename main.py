import pandas as pd

print("Program başladı")

df = pd.read_csv("data/tmdb_ready_for_embedding_fe.csv")

print("Dosya okundu")
print(df.head())
