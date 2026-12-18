import pandas as pd

def load(path):
    """
    Data loading and text trimming
    """
    df = pd.read_csv(path)
    df["region"] = df["region"].str.strip()
    return df.dropna(subset= ["amount"])
