# %%
import pandas as pd
df = pd.read_csv("ventas_estufas.csv")
df.tail(3)
# %%
df["ingreso"] = df["unidades"] * df["precio_unitario"]
df.head()
# %%
por_region=df.groupby("region")["ingreso"].sum()
por_region.sort_values(ascending=False)
# %%
df.loc[(df["producto"] == "Estufa A") & (df["region"] == "Biobio"), ["mes", "unidades"]] 
# %%
