class Empresa:
    dimension=0
    matriz=[]

    def __init__(self,dimension):
        self.dimension=dimension

    def crear_matriz(self):
        self.matriz=[]
        for i in range(self.dimension):
            filas=[]
            for j in range(self.dimension):
                filas.append(None)
            self.matriz.append(filas)
    
    def agregar_productos(self,nombre,peso,precio,categoria):
        for i in range(self.dimension):
            for j in range(self.dimension):
                if self.matriz[i][j] is None:
                    self.matriz[i][j]={"nombre": nombre, "peso":peso, "precio":precio, "categoria":categoria}
                    return True
        return False
    
    def inventario(self):
        total=0
        for i in range(self.dimension):
            for j in range(self.dimension):
                if self.matriz is not None:
                    total+=1
        print(f"El total de productos es: {total}")
        print("   ")
    
    def agrupar_por_categoria(self):
        categorias=[]
        for i in range(self.dimension):
            for j in range(self.dimension):
                producto=self.matriz[i][j]
                categoria=producto["categoria"]
                existe=False
                for x in categorias:
                    if x==categoria:
                        existe=True
                        break
                if existe==False:
                    categorias.append(categoria)
        
        grupo={}
        for y in range(len(categorias)):
            categoria=categorias[y]
            nueva_matriz=[]
            for i in range(self.dimension):
                filas=[]
                for j in range(self.dimension):
                    filas.append(None)
                nueva_matriz.append(filas)
            grupo[categoria]=nueva_matriz

        for i in range(self.dimension):
            for j in range(self.dimension):
                producto=self.matriz[i][j]
                if producto is not None:
                    categoria=producto["categoria"]
                    grupo[categoria][i][j]=producto
        return grupo
    
    def mostrar_por_categoria(self, grupos):
        claves=[]
        for z in grupos:
            claves.append(z)

        for a in range(len(claves)):
            categoria=claves[a]
            nueva_matriz= grupos[categoria]
            contador=0
            for i in range(self.dimension):
                for j in range(self.dimension):
                    if self.matriz[i][j] is not None:
                        contador+=1

            print(f"Categoria: {categoria}, cantidad: {contador}")
            for i in range(self.dimension):
                print(nueva_matriz[i])
            print("         ")
            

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


        



    
    

        
        


    

                
                