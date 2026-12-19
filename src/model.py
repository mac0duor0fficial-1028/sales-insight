import pandas as pd
import numpy as np

def train_mean_model(df: pd.DataFrame, target_col: str) -> float:
    return float(df[target_col].mean())

def predict_mean(df: pd.DataFrame, global_mean: float) -> np.ndarray:
    return np.full(shape=len(df), fill_value=global_mean)

