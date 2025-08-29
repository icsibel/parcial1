#from punto1 import EmpresaAgricolaMatriz
#from punto2 import VentasD1

def menu():
    while True:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Punto 8 - Empresa Agrícola")
        print("2. Punto 2 - Ventas D1 (Abril)")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                #size = int(input("Ingrese el tamaño de la matriz (n para n x n): "))
                print("punto 8")
                #input("\nPresiona ENTER para volver al menú...")

            case "2":
                #filas = int(input("Ingrese el número de vendedores: "))
                print("punto 2")
                #input("\nPresiona ENTER para volver al menú...")

            case "3":
                print("Saliendo del programa...")
                break

            case _:
                print("Opción inválida, intente de nuevo.")

if __name__ == "__main__":
    menu()
