import matplotlib.pyplot as plt

def ventas_por_producto(df):
    resumen = df.groupby("Producto")["Total"].sum().sort_values(ascending=False)
    print("\nVentas por producto:")
    print(resumen)
    resumen.plot(kind="bar")
    plt.title("Ventas por producto")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def ventas_por_categoria(df):
    resumen_cat = df.groupby("Categoria")["Total"].sum().sort_values(ascending=False)
    print("\nVentas por categoría:")
    print(resumen_cat)
    resumen_cat.plot(kind="bar", color=["#1f77b4", "#ff7f0e", "#2ca02c"])
    plt.title("Ventas por categoría")
    plt.xticks(rotation=0)
    plt.ylabel("Total vendido")
    plt.tight_layout()
    plt.show()

def mejores_clientes(df):
    clientes = df.groupby("Cliente")["Total"].sum().sort_values(ascending=False)
    print("\nMis mejores clientes:")
    print(clientes.head(10))
    return clientes

def categoria_favorita(cliente, df):
    ventas_cliente = df[df["Cliente"] == cliente]
    if ventas_cliente.empty:
        return None
    gasto_por_cat = ventas_cliente.groupby("Categoria")["Total"].sum()
    return gasto_por_cat.idxmax()