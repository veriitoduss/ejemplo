import funciones

ARCHIVO = "archivo_ejemplo.csv"

while True:
    print("MENÚ")
    print("1. Ver estudiantes")
    print("2. Agregar estudiante")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        ests = funciones.leer_estudiantes(ARCHIVO)
        for e in ests:
            print(f"{e['nombre']} - {e['edad']} años - {e['curso']}")

    elif opcion == "2":
        nombre = input("Nombre: ")
        edad = input("Edad: ")
        curso = input("Curso: ")

        if not funciones.validar_nombre(nombre):
            print("⚠️ Nombre inválido")
            continue

        if not funciones.validar_edad(edad):
            print("⚠️ Edad inválida")
            continue

        if not funciones.validar_curso(curso):
            print("⚠️ Curso inválido")
            continue

        funciones.agregar_estudiante(ARCHIVO, nombre, edad, curso)
        print("Estudiante agregado con éxito")

    elif opcion == "3":
        break

    else:
        print("Opción no válida")
