# validacion de datos
def validar_nombre(nombre):
    return nombre.isalpha() and len(nombre) >= 2

def validar_edad(edad):
    return edad.isdigit() and 15 <= int(edad) <= 120

def validar_curso(curso):
    return len(curso) >= 3

# Leer archivo CSV
def leer_estudiantes(archivo):
    lista = []
    with open(archivo, "r", encoding="utf-8") as f:
        next(f)  # saltar el encabezado
        for linea in f:
            nombre, edad, curso = linea.strip().split(",")
            lista.append({"nombre": nombre, "edad": edad, "curso": curso})
    return lista

# Agregar estudiante al CSV

def agregar_estudiante(archivo, nombre, edad, curso):
    with open(archivo, "a", encoding="utf-8") as f:
        f.write(f"{nombre},{edad},{curso}\n")
