"""Modelo: reglas del negocio. No usa PyQt."""
PRODUCTOS = {"Cuaderno universitario": 2.4, "Esfero azul": 0.45, "Resma de papel": 4.8, "Carpeta archivadora": 1.9, "Calculadora": 12.5}
DESCUENTO = 0.10

class Linea:
    def __init__(self, comprador, artículo, cantidad, fecha, modo, frecuente):
        if not comprador.strip():
            raise ValueError("Ingrese el nombre del comprador.")
        if artículo not in PRODUCTOS:
            raise ValueError("Elija un artículo de la lista.")
        if not 1 <= cantidad <= 20:
            raise ValueError("La cantidad debe estar entre 1 y 20.")
        self.comprador = comprador.strip()
        self.artículo = artículo
        self.cantidad = cantidad
        self.fecha = fecha
        self.modo = modo
        self.frecuente = frecuente

    def subtotal(self):
        bruto = PRODUCTOS[self.artículo] * self.cantidad
        if self.frecuente:
            bruto = bruto * (1 - DESCUENTO)
        return round(bruto, 2)

class Registro:
    def __init__(self):
        self.lineas = []

    def agregar(self, linea):
        self.lineas.append(linea)

    def eliminar(self, indice):
        if not 0 <= indice < len(self.lineas):
            raise ValueError("Seleccione una fila de la tabla.")
        self.lineas.pop(indice)

    def total(self):
        return round(sum(l.subtotal() for l in self.lineas), 2)
