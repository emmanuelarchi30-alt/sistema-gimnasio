import json
import os

ARCHIVO = "clientes.json"

def cargar_clientes():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r") as f:
            return json.load(f)
    return []

def guardar_clientes(clientes):
    with open(ARCHIVO, "w") as f:
        json.dump(clientes, f, indent=4)

def crear_cliente(clientes):
    try:
        nombre = input("Nombre: ")
        edad = int(input("Edad: "))
        plan = input("Plan (mensual/trimestral/anual): ")
        estado = input("Estado (activo/inactivo): ")

        cliente = {
            "id": len(clientes) + 1,
            "nombre": nombre,
            "edad": edad,
            "plan": plan,
            "estado": estado
        }

        clientes.append(cliente)
        guardar_clientes(clientes)
        print("Cliente creado")

    except:
        print("Error en los datos")

def listar_clientes(clientes):
    for c in clientes:
        print(c)

def menu():
    clientes = cargar_clientes()

    while True:
        print("\n1. Crear cliente")
        print("2. Listar clientes")
        print("3. Salir")

        opcion = input("Opción: ")

        if opcion == "1":
            crear_cliente(clientes)
        elif opcion == "2":
            listar_clientes(clientes)
        elif opcion == "3":
            break
        else:
            print("Opción inválida")

menu() 
