from punto_8 import Empresa
from punto2 import VentasD1

def menu():
    while True:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Punto 8 - Empresa Agrícola")
        print("2. Punto 2 - Ventas D1 (Abril)")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        match opcion:
            case "1":
                empresa=Empresa(3)
                empresa.crear_matriz()
                empresa.agregar_productos("papas", 23 , 50000, "verdura")
                empresa.agregar_productos("fresa", 3 , 30000, "fruta")
                empresa.agregar_productos("arroz", 10 , 20000, "grano")
                empresa.agregar_productos("banano", 6 , 15000, "fruta")
                empresa.agregar_productos("pimenton", 2 , 4000, "verdura")
                empresa.agregar_productos("mango", 10 , 40000, "fruta")
                empresa.agregar_productos("frijoles", 34 , 10000, "grano")
                empresa.agregar_productos("perejil", 6 , 15000, "verdura")
                empresa.agregar_productos("aguacate", 7 , 60000 , "fruta")

                empresa.inventario()
                grupo=empresa.agrupar_por_categoria()

                empresa.mostrar_por_categoria(grupo)
                input("\nPresiona ENTER para volver al menú...")

            case "2":
                filas = int(input("Ingrese el número de vendedores: "))
                ventas = VentasD1(filas)
                ventas.crearMatriz()
                ventas.llenarMatriz()
                ventas.mostrarMatriz()
                ventas.calcularVentasAbril()
                input("\nPresiona ENTER para volver al menú...")

            case "3":
                print("Saliendo del programa...")
                break

            case _:
                print("Opción inválida, intente de nuevo.")

if __name__ == "__main__":
    menu()
