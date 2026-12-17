import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication
import PyQt6.QtWebEngineWidgets  # debe ir antes de crear QApplication

from modelo import GestorLibro
from vista import Vista
from controlador import Controlador

if __name__ == "__main__":
    QApplication.setAttribute(Qt.ApplicationAttribute.AA_ShareOpenGLContexts)
    app = QApplication(sys.argv)
    modelo = GestorLibro()
    vista = Vista()
    controlador = Controlador(modelo, vista)
    vista.show()
    sys.exit(app.exec())
