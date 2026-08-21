def calcular_promedio():
    try:
        with open("datos.txt", "r") as archivo:
            contenido = archivo.read()
    except FileNotFoundError:
        print("El archivo 'datos.txt' no existe")
        return

    try:
        numeros = [int(x) for x in contenido.split()]
    except ValueError:
        print("El archivo contiene datos que no son números")
        return

    try:
        resultado = sum(numeros) / len(numeros)
        print(f"El promedio es: {resultado}")
    except ZeroDivisionError:
        print("El archivo está vacío, no se puede calcular el promedio")