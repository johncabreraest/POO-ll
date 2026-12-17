class Controlador:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

        self.vista.btn_registrar.clicked.connect(self.registrar)
        self.vista.btn_prestar.clicked.connect(self.prestar)
        self.vista.btn_grafico.clicked.connect(self.ver_grafico)

        self.vista.mostrar(self.modelo.libros)

    def registrar(self):
        try:
            titulo, autor, ejemplares = self.vista.pedir_registro()
            nuevo = self.modelo.registrar(titulo, autor, ejemplares)
            self.vista.mostrar(self.modelo.libros)
            self.vista.limpiar_registro()
            self.vista.mensaje(f"Registrado con el código {nuevo.codigo}.")
        except ValueError as e:
            self.vista.error(str(e))

    def prestar(self):
        try:
            codigo, cantidad = self.vista.pedir_operacion()
            libro = self.modelo.buscar(codigo)
            if not self.vista.confirmar(
                f"«{libro.titulo}» · cantidad: {cantidad}\n¿Confirma la operación «Prestar»?"
            ):
                return
            libro = self.modelo.prestar(codigo, cantidad)
            self.vista.mostrar(self.modelo.libros)
            self.vista.mensaje(f"Listo. Quedan {libro.ejemplares} ejemplares.")
        except ValueError as e:
            self.vista.error(str(e))

    def ver_grafico(self):
        self.vista.mostrar_grafico(self.modelo.libros)
