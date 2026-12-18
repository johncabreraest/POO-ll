"""Punto de entrada: COMPLETE ESTE ARCHIVO."""
import sys
from PyQt6.QtWidgets import QApplication
from modelo import Registro, PRODUCTOS
from vista import Ventana
from controlador import Controlador

if __name__ == "__main__":
    app = QApplication(sys.argv)
    # TODO 10: cree la vista con la lista de productos del modelo
    #   vista = Ventana(list(PRODUCTOS))
    vista = Ventana(list(PRODUCTOS))
    # TODO 11: cree el controlador con la vista y un Registro() y GUÁRDELO en una variable
    #   (si no se guarda, Python lo borra y los botones dejan de funcionar)
    controlador = Controlador(vista, Registro())
    # TODO 12: muestre la ventana
    vista.show()
    sys.exit(app.exec())
