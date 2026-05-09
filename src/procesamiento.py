import pandas as pd

def limpiar_datos(df):
    print("\nValores nulos antes:")
    print(df.isnull().sum())

    df = df.dropna().copy()
    df["Fecha"] = pd.to_datetime(df["Fecha"])
    df = df[df["Cantidad"] > 0]
    df = df[df["Precio_Unitario"] > 0]

    print("\n¡Datos limpios con éxito!")
    return df