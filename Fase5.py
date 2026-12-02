# catalogo con 7 peliculas o series
# cada fila tiene: [titulo, ano, calificacion, genero]
catalogo = [
    ["Matrix", 1999, 9, "Ciencia Ficcion"],
    ["Dune", 2021, 8, "Ciencia Ficcion"],
    ["Coco", 2017, 9, "Animacion"],
    ["Batman", 2022, 7, "Accion"],
    ["Oppenheimer", 2023, 9, "Drama"],
    ["Cars", 2006, 6, "Animacion"],
    ["Intensamente 2", 2024, 8, "Animacion"]
]


# funcion para contar cuantos titulos cumplen los dos criterios
def contar_titulos(lista_titulos, umbral_nota, ano_limite):
    contador = 0

    for fila in lista_titulos:
        ano = fila[1]
        calificacion = fila[2]

        # revisamos si cumple las dos cosas al mismo tiempo
        if calificacion >= umbral_nota and ano >= ano_limite:
            contador = contador + 1

    return contador


# criterios que vamos a pedir o poner
umbral_calificacion = 8
ano_minimo = 2020

# llamamos la funcion y guardamos el total
total_cumplen = contar_titulos(catalogo, umbral_calificacion, ano_minimo)

# mostramos el resultado final
print("Total de titulos que cumplen ambos criterios:", total_cumplen)