from grafico_plotly import mostrar_grafico_cupos


class ControladorPaquetes:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

        self.vista.btn_registrar.clicked.connect(self.registrar)
        self.vista.btn_reservar.clicked.connect(self.reservar)
        self.vista.btn_grafico.clicked.connect(self.ver_grafico)

        self.modelo.cargar_iniciales()
        self.vista.mostrar_tabla(self.modelo.paquetes)

    def registrar(self):
        try:
            destino, precio, cupos = self.vista.datos_registro()
            paquete = self.modelo.registrar(destino, precio, cupos)
        except ValueError as e:
            self.vista.mostrar_error(str(e))
            return

        self.vista.mostrar_tabla(self.modelo.paquetes)
        self.vista.limpiar_registro()
        self.vista.mostrar_info(f"Paquete registrado con el código {paquete.codigo}.")

    def reservar(self):
        try:
            codigo, cantidad = self.vista.datos_reserva()
            if not self.vista.confirmar(
                f"¿Confirmar reserva de {cantidad} cupo(s) para el paquete {codigo}?"
            ):
                return
            paquete = self.modelo.reservar_cupos(codigo, cantidad)
        except ValueError as e:
            self.vista.mostrar_error(str(e))
            return

        self.vista.mostrar_tabla(self.modelo.paquetes)
        self.vista.mostrar_info(
            f"Reserva realizada. Quedan {paquete.cupos} cupos en {paquete.destino}."
        )

    def ver_grafico(self):
        mostrar_grafico_cupos(self.modelo.paquetes)
