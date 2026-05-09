from load_data import cargar_datos
from procesamiento import limpiar_datos
from analisis import (
    ventas_por_producto,
    ventas_por_categoria,
    mejores_clientes,
    categoria_favorita,
)
from model_ML import entrenar_model
from recomendacion import recomendar

regalo_por_categoria = {
    "Acabados": "Kit de pintura + rodillo",
    "Construccion": "Bolsa de cemento de 5 kg",
    "Herramientas": "Kit de herramientas básicas",
}

def main():
    # 1. Cargar y limpiar datos
    df = cargar_datos()
    df = limpiar_datos(df)

    # 2. Si el Excel no trae columna "Categoria", la creamos con un mapeo de respaldo
    if "Categoria" not in df.columns:
        mapeo_categoria = {
            "Cemento": "Construccion",
            "Ladrillo": "Construccion",
            "Arena": "Construccion",
            "Varilla": "Construccion",
            "Pintura": "Acabados",
            "Barniz": "Acabados",
            "Yeso": "Acabados",
            "Taladro": "Herramientas",
            "Martillo": "Herramientas",
            "Destornillador": "Herramientas",
            "Sierra": "Herramientas",
        }
        df["Categoria"] = df["Producto"].map(mapeo_categoria)
        df["Categoria"] = df["Categoria"].fillna("Otros")

    ventas_por_producto(df)
    ventas_por_categoria(df)         

    clientes_ranking = mejores_clientes(df)
    top_3_clientes = clientes_ranking.head(3).index.tolist()

    modelo, matriz, le = entrenar_model(df)

    print("\nTop 3 clientes potenciales y sus recomendaciones:")
    for cliente in top_3_clientes:
        recomendaciones = recomendar(cliente, matriz, modelo, le, top_n=3)
        cat_fav = categoria_favorita(cliente, df)
        regalo = regalo_por_categoria.get(cat_fav, "Regalo sorpresa")

        print(f"\nCliente: {cliente}")
        print(f"Categoría favorita: {cat_fav}")
        print(f"Productos recomendados: {recomendaciones}")
        print(f"Regalo sugerido: {regalo}")

if __name__ == "__main__":
    main()