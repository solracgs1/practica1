def recomendar(cliente, matriz, modelo, le, top_n=3):
    if cliente not in matriz.index:
        return ["cliente no existe"]

    vector = matriz.loc[[cliente]].values
    distancia, indices = modelo.kneighbors(vector, n_neighbors=top_n + 1)
    indices_vecinos = indices.flatten()[1:]

    vecinos_data = matriz.iloc[indices_vecinos]
    recomendaciones = vecinos_data.mean().sort_values(ascending=False)

    top_indices = recomendaciones.index[:top_n].astype(int)
    productos = le.inverse_transform(top_indices)
    return list(productos)