class Paquete:
    def __init__(self, codigo: int, destino: str, precio: float, cupos: int):
        destino_limpio = destino.strip()
        if not destino_limpio:
            raise ValueError("El destino no puede estar vacío.")
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        if cupos < 0:
            raise ValueError("Los cupos no pueden ser negativos.")

        self.codigo = int(codigo)
        self.destino = destino_limpio
        self.precio = float(precio)
        self.cupos = int(cupos)

    def reservar(self, cantidad: int) -> bool:
        if cantidad <= 0 or cantidad > self.cupos:
            raise ValueError(f"Solo hay {self.cupos} cupos disponibles.")
        self.cupos -= int(cantidad)
        return True

    def __str__(self) -> str:
        return (
            f"Código: {self.codigo} | Destino: {self.destino} | "
            f"Precio: ${self.precio:.2f} | Cupos: {self.cupos}"
        )


class GestorPaquetes:
    def __init__(self):
        self.paquetes: list[Paquete] = []
        self._siguiente_codigo = 1

    def cargar_iniciales(self):
        if not self.paquetes:
            self.registrar("Galapagos", 950.00, 20)
            self.registrar("Montañita", 180.00, 30)

    def registrar(self, destino: str, precio: float, cupos: int) -> Paquete:
        paquete = Paquete(self._siguiente_codigo, destino, precio, cupos)
        self.paquetes.append(paquete)
        self._siguiente_codigo += 1
        return paquete

    def buscar_por_codigo(self, codigo: int) -> Paquete | None:
        for p in self.paquetes:
            if p.codigo == codigo:
                return p
        return None

    def reservar_cupos(self, codigo: int, cantidad: int) -> Paquete:
        paquete = self.buscar_por_codigo(codigo)
        if paquete is None:
            raise ValueError(f"No existe un paquete con código {codigo}.")
        paquete.reservar(cantidad)
        return paquete    