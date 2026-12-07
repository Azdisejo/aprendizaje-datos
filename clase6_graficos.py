# %%
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ventas_estufas.csv")
df["ingreso"] = df["unidades"] * df["precio_unitario"]
df["fecha"] = pd.to_datetime(df["mes"])

# %%
unidades_mes = df.groupby("fecha")["unidades"].sum()
unidades_mes.plot()
plt.show()

# %%
plt.figure(figsize=(8, 4))
plt.plot(unidades_mes.index, unidades_mes.values, marker="o")
plt.title("Unidades vendidas de estufas por mes (2026)")
plt.xlabel("Mes")
plt.ylabel("Unidades")
plt.grid(True)
plt.show()
# %%
tabla = pd.pivot_table(df, values="unidades", index="fecha", columns="producto", aggfunc="sum")
tabla.plot(figsize=(8, 4), marker="o")
plt.title("Unidades por producto y mes (2026)")
plt.xlabel("Mes")
plt.ylabel("Unidades")
plt.grid(True)
plt.show()
# %%
ingreso_region = df.groupby("region")["ingreso"].sum()
ingreso_region.plot(kind="bar", figsize=(6, 4))
plt.title("Ingreso total por región (abr–sep 2026)")
plt.ylabel("Ingreso ($)")
plt.xticks(rotation=0)
plt.show()
# %%
ingreso_producto = df.groupby("producto")["ingreso"].sum()
(ingreso_producto/1_000_000).plot(kind="bar", figsize=(6, 4))
plt.title("Ingreso por producto (abr-sep 2026)")
plt.ylabel("Ingreso (millones de $)")
plt.xticks(rotation=0)
plt.savefig("graficos/unidades_por_mes.png", dpi=150, bbox_inches="tight")
plt.show()
print(ingreso_producto["Estufa A"] / ingreso_producto["Estufa B"])
# %%
