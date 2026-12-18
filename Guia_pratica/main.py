import sys
from PyQt6.QtWidgets import QApplication
from modelo import GestorPaquetes
from vista import VistaPaquetes
from controlador import ControladorPaquetes


def main():
    app = QApplication(sys.argv)
    modelo = GestorPaquetes()
    vista = VistaPaquetes()
    controlador = ControladorPaquetes(modelo, vista)
    vista.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
