class VentasD1:
    matriz = []
    size_filas = 0
    size_columnas = 12

    def __init__(self, filas):
        self.size_filas = filas
        self.size_columnas = 12
        self.matriz = []

    def crearMatriz(self):
        self.matriz = []
        for i in range(self.size_filas):
            fila = []
            for j in range(self.size_columnas):
                fila.append(0)
            self.matriz.append(fila)

    def llenarMatriz(self):
        print("=== Registro de ventas mensuales (12 meses) por vendedor ===")
        for i in range(self.size_filas):
            print(f"\nVendedor {i+1}:")
            for j in range(self.size_columnas):
                valor = int(input(f"Ingrese ventas del mes {j+1}: "))
                self.matriz[i][j] = valor

    def calcularVentasAbril(self):
        total_abril = 0
        for i in range(self.size_filas):
            total_abril += self.matriz[i][3]
        print("\n=== INFORME DE VENTAS ABRIL ===")
        print("Total de ventas en abril:", total_abril)

    def mostrarMatriz(self):
        print("\nMatriz de ventas:")
        for fila in self.matriz:
            print(fila)
        print("")


ventas = VentasD1(3)
ventas.crearMatriz()
ventas.llenarMatriz()
ventas.mostrarMatriz()
ventas.calcularVentasAbril()
