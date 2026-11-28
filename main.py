import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/sample.csv")
print(df.head())
print(df.isna().sum())
# TODO: count titles by type and plot release years.
