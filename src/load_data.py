import pandas as pd

def cargar_datos():
    df = pd.read_excel("data/ventas.xlsx")
    print("\nRegistros")
    print(df.head())
    print("\nInformacion datos")
    print(df.info())
    return df