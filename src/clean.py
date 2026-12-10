import pandas as pd

def load(path):
    df = pd.read_csv(path)
    df["region"] = df["region"].str.strip()
    return df.dropna(subset=["amount"])

