ARCHIVO = "notas.txt"

def guardar_nota(nota):
    with open(ARCHIVO, "a") as f:
        f.write(nota + "\n")

def ver_notas():
    try:
        with open(ARCHIVO, "r") as f:
            notas = f.readlines()
            if not notas:
                print("No hay notas guardadas")
            else:
                print("\n--- NOTAS ---")
                for i, nota in enumerate(notas):
                    print(f"{i+1}. {nota.strip()}")
    except:
        print("No hay notas aún")

def menu():
    print("\n--- GESTOR DE NOTAS ---")
    print("1. Agregar nota")
    print("2. Ver notas")
    print("3. Salir")

while True:
    menu()
    opcion = input("Elige una opción: ")

    if opcion == "1":
        nota = input("Escribe tu nota: ")
        guardar_nota(nota)
        print("✔ Nota guardada")

    elif opcion == "2":
        ver_notas()

    elif opcion == "3":
        print("Adiós")
        break

    else:
        print("Opción inválida")