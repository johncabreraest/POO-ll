"""Controlador: COMPLETE ESTE ARCHIVO.
Une la vista (vista.py) con el modelo (modelo.py). No cree componentes aquí."""
from modelo import Linea


class Controlador:
    def __init__(self, vista, registro):
        self.vista = vista
        self.registro = registro
        # TODO 1: conecte los tres botones con sus métodos (sin paréntesis)
        self.vista.btn_agregar.clicked.connect(self.agregar)
        self.vista.btn_eliminar.clicked.connect(self.eliminar)
        self.vista.btn_limpiar.clicked.connect(self.vista.limpiar)

    def agregar(self):
        # TODO 2: pida los datos a la vista
        comprador, artículo, cantidad, fecha, modo, frecuente = self.vista.datos()
        # TODO 3: cree la Linea del modelo dentro de try/except ValueError
        try:
            linea = Linea(comprador, artículo, cantidad, fecha, modo, frecuente)
        except ValueError as e:
            self.vista.error(str(e))
            return
        # TODO 4: agregue la línea al registro
        self.registro.agregar(linea)
        # TODO 5: muestre la fila en la tabla de la vista
        self.vista.agregar_fila([
            linea.comprador,
            linea.artículo,
            linea.cantidad,
            linea.fecha,
            linea.modo,
            f"${linea.subtotal():.2f}",
        ])
        # TODO 6: actualice el total y limpie el formulario
        self.vista.mostrar_total(self.registro.total())
        self.vista.limpiar()

    def eliminar(self):
        # TODO 7: lea la fila seleccionada (self.vista.fila_seleccionada())
        fila = self.vista.fila_seleccionada()
        if fila == -1:
            self.vista.error("Seleccione una fila de la tabla.")
            return
        # TODO 8: pida confirmación con self.vista.confirmar("¿Eliminar la fila seleccionada?")
        if not self.vista.confirmar("¿Eliminar la fila seleccionada?"):
            return
        # TODO 9: elimine en el modelo y en la vista, y actualice el total
        try:
            self.registro.eliminar(fila)
            self.vista.quitar_fila(fila)
            self.vista.mostrar_total(self.registro.total())
        except ValueError as e:
            self.vista.error(str(e))
