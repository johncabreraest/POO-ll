class Paquete:
    def __init__(self, codigo, destino, precio, cupos):
        self.codigo=codigo
        self.destino=destino
        self.precio=precio
        self.cupos=cupos

    def reservar(self, cantidad):
        if cantidad <=0 or cantidad > self.cupos:
            print(f"Error: solo hay: {self.cupos} cupos")
            return False
    
        self.cupos-=cantidad
        print(f"Quedan, {self.cupos} cupos")
        return True
    
    def __str__(self):
        return(f"codigo: {self.codigo} | destino: {self.destino} | precio: {self.precio} | cupos: {self.cupos}")

    def buscar_por_codigo(paquetes, codigo):
        for p in paquetes:
            if p.codigo==codigo:
                return p
            return None

    
def main():
      
    paquetes=[
        Paquete (1, "Galapagos", 950.00, 20)
        Paquete (2, "Montañita", 180.00, 30)
    ]
    while True:
        print("Registrar paquete")
        print("Mostrar paquete")
        print("Reservar cupos")
        print("Salir")

        opcion = input("Escriba una opcion:").strip

        if opcion=="1":
            destino = input("destino:" ).strip
            precio= float(input("El precio es: "))
            cupos = int(input("cupos: "))
            codigo=  len(paquetes)      

        elif opcion=="2":
            for p in paquetes:
                print(p)
        elif opcion=="3":

        #elif opcion=="4":
            print("Saliendo...")

            break
        else:
            print("opcion no valida.")
