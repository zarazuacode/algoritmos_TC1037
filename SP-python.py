def menu():
    print("---------------------------------------------------------------")
    print("¿Qué deseas hacer? (Selecciona el número)")
    print("1. Registrar una venta")
    print("2. Registrar llegada de artículos al almacén (reabastecimiento)")
    print("3. Consultar el inventario disponible")
    print("4. Salir del programa")


def registroventa(inventario, stock, precios, ventas, ventatotal, cantventatotal):
    print("Registrar una venta seleccionada")
    print("Selecciona el número de artículo de la lista, numerandolos en orden desde el 0:")
    print(inventario)
    Aseleccion = int(input())

    if Aseleccion >= 0 and Aseleccion <= 4:
        inventario[Aseleccion]
        print("Numera la cantidad de artículos a vender:")
        Sseleccion = int(input())

        if Sseleccion > 0:
            restante= stock[Aseleccion] - Sseleccion
            if restante < 0:
                print("Stock insuficiente de artículos, venta inválida")
            else:
                print("Venta válida")
                stock[Aseleccion]-= Sseleccion
                ventas[Aseleccion]+= Sseleccion

                costoventa= precios[Aseleccion] * Sseleccion
                ventatotal+= costoventa
                cantventatotal+= Sseleccion
        elif Sseleccion <= 0:
            print("Venta inválida. Escribe un número positivo")
    else:
        print("elige una opción válida")

    return ventatotal, cantventatotal


def reabastecer_almacen(inventario, stock):
    print("Reabastecimiento seleccionado")
    print("Selecciona el número de artículo de la lista a reabastecer, numerandolos en orden desde el 0: ")
    print(inventario)
    Aseleccion = int(input())

    if Aseleccion >= 0 and Aseleccion <= 4:
        inventario[Aseleccion]
        print("Numera la cantidad de artículos a reabastecer:")
        Sseleccion = int(input())

        if Sseleccion < 1:
            print("Operación inválida, debe ser un número positivo ")

        if Sseleccion >= 1:
            stock[Aseleccion] += Sseleccion
            print("Operación sucesiva")
    else:
        print("Elige una opción válida")


def inv(inventario, stock, precios, ventas):
    print("Consulta de inventario disponible")
    print("---------------------------------")
    for i in range(5):
        print("Artículo", i+1, ":", inventario[i], "/ Precio: ", precios[i], "/ Stock disponible: ", stock[i], "/ Ventas totales", ventas[i])


def main():
    print("Ferretería Tec de Monterrey")
    print("---------------------------")

    inventario= ["Clavo", "Tornillo", "PVC", "Destornillador", "Madera"]
    stock= [100,50,40,70,60]
    precios= [2,4,12,100,20]
    ventas = [0, 0, 0, 0,0]
    print("Inventario actual:", inventario)

    eleccion= 0
    ventatotal= 0
    cantventatotal= 0

    while eleccion != 4:
        menu()
        eleccion = int(input(""))

        if eleccion < 1 or eleccion > 4:
            print("Elección inválida, elige una opción válida")
            eleccion = 0
        elif eleccion == 1:
            ventatotal, cantventatotal = registroventa(inventario, stock, precios, ventas, ventatotal, cantventatotal)
        elif eleccion == 2:
            reabastecer_almacen(inventario, stock)
        elif eleccion == 3:
            inv(inventario, stock, precios, ventas)

    print("--------------------------------")
    print("Programa cerrado")
    print("Registro de ventas")
    print("Número de artículos vendidos: ", cantventatotal)
    print("Total de venta: $", ventatotal)


main()