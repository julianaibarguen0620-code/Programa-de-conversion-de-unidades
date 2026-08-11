# Programa que convierte unidades de longitud, masa y tiempo

def menu_longitud():
    print("\n1. Milimetros")
    print("2. Centimetros")
    print("3. Metros")
    print("4. Kilometros")
    print("5. Pulgadas")
    print("6. Pies")
    print("7. Millas")

    op1 = input("Unidad de origen: ")
    op2 = input("Unidad destino: ")
    valor = float(input("Valor: "))

    # todo lo paso a metros primero
    if op1 == "1":
        metros = valor * 0.001
    elif op1 == "2":
        metros = valor * 0.01
    elif op1 == "3":
        metros = valor
    elif op1 == "4":
        metros = valor * 1000
    elif op1 == "5":
        metros = valor * 0.0254
    elif op1 == "6":
        metros = valor * 0.3048
    elif op1 == "7":
        metros = valor * 1609.344
    else:
        print("Opcion invalida")
        return

    # ahora de metros a la unidad que pidio
    if op2 == "1":
        resultado = metros / 0.001
    elif op2 == "2":
        resultado = metros / 0.01
    elif op2 == "3":
        resultado = metros
    elif op2 == "4":
        resultado = metros / 1000
    elif op2 == "5":
        resultado = metros / 0.0254
    elif op2 == "6":
        resultado = metros / 0.3048
    elif op2 == "7":
        resultado = metros / 1609.344
    else:
        print("Opcion invalida")
        return

    print("Resultado:", round(resultado, 4))


def menu_masa():
    print("\n1. Miligramos")
    print("2. Gramos")
    print("3. Kilogramos")
    print("4. Toneladas")
    print("5. Libras")
    print("6. Onzas")

    op1 = input("Unidad de origen: ")
    op2 = input("Unidad destino: ")
    valor = float(input("Valor: "))

    if op1 == "1":
        gramos = valor * 0.001
    elif op1 == "2":
        gramos = valor
    elif op1 == "3":
        gramos = valor * 1000
    elif op1 == "4":
        gramos = valor * 1000000
    elif op1 == "5":
        gramos = valor * 453.592
    elif op1 == "6":
        gramos = valor * 28.3495
    else:
        print("Opcion invalida")
        return

    if op2 == "1":
        resultado = gramos / 0.001
    elif op2 == "2":
        resultado = gramos
    elif op2 == "3":
        resultado = gramos / 1000
    elif op2 == "4":
        resultado = gramos / 1000000
    elif op2 == "5":
        resultado = gramos / 453.592
    elif op2 == "6":
        resultado = gramos / 28.3495
    else:
        print("Opcion invalida")
        return

    print("Resultado:", round(resultado, 4))


def menu_tiempo():
    print("\n1. Segundos")
    print("2. Minutos")
    print("3. Horas")
    print("4. Dias")
    print("5. Semanas")

    op1 = input("Unidad de origen: ")
    op2 = input("Unidad destino: ")
    valor = float(input("Valor: "))

    if op1 == "1":
        segundos = valor
    elif op1 == "2":
        segundos = valor * 60
    elif op1 == "3":
        segundos = valor * 3600
    elif op1 == "4":
        segundos = valor * 86400
    elif op1 == "5":
        segundos = valor * 604800
    else:
        print("Opcion invalida")
        return

    if op2 == "1":
        resultado = segundos
    elif op2 == "2":
        resultado = segundos / 60
    elif op2 == "3":
        resultado = segundos / 3600
    elif op2 == "4":
        resultado = segundos / 86400
    elif op2 == "5":
        resultado = segundos / 604800
    else:
        print("Opcion invalida")
        return

    print("Resultado:", round(resultado, 4))


# programa principal
while True:
    print("\n--- CONVERSOR DE UNIDADES ---")
    print("1. Longitud")
    print("2. Masa")
    print("3. Tiempo")
    print("4. Salir")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        menu_longitud()
    elif opcion == "2":
        menu_masa()
    elif opcion == "3":
        menu_tiempo()
    elif opcion == "4":
        print("Chao")
        break
    else:
        print("Opcion invalida, intenta de nuevo")