import os
from PyQt6 import uic
from PyQt6.QtWidgets import (
    QMainWindow,
    QTableWidgetItem,
    QMessageBox,
    QDialog,
    QVBoxLayout,
)

CARPETA = os.path.dirname(os.path.abspath(__file__))


class Vista(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(os.path.join(CARPETA, "ventana.ui"), self)

    # ----- pedir datos -----
    def pedir_registro(self):
        return (
            self.txt_titulo.text(),
            self.txt_autor.text(),
            self.spn_ejemplares.value(),
        )

    def pedir_operacion(self):
        return self.spn_codigo.value(), self.spn_cantidad.value()

    # ----- mostrar -----
    def mostrar(self, lista):
        self.tabla.setRowCount(len(lista))
        for fila, libro in enumerate(lista):
            valores = [libro.codigo, libro.titulo, libro.autor, libro.ejemplares]
            for col, valor in enumerate(valores):
                self.tabla.setItem(fila, col, QTableWidgetItem(str(valor)))

    def limpiar_registro(self):
        self.txt_titulo.clear()
        self.txt_autor.clear()
        self.spn_ejemplares.setValue(0)

    def mensaje(self, texto):
        QMessageBox.information(self, "Biblioteca del Barrio", texto)

    def error(self, texto):
        QMessageBox.warning(self, "Error", f"Error: {texto}")

    def confirmar(self, texto):
        r = QMessageBox.question(self, "Confirmar", texto)
        return r == QMessageBox.StandardButton.Yes

    # ----- gráfico -----
    def mostrar_grafico(self, lista):
        try:
            import sys
            import plotly.graph_objects as go
            from grafico_plotly import GraficoPlotly
        except ImportError as e:
            print("SYS.EXECUTABLE:", sys.executable)
            print("DETALLE IMPORTERROR:", repr(e))
            self.error(f"instale plotly y PyQt6-WebEngine: pip install plotly PyQt6-WebEngine\n({e})")
            return


        dialogo = QDialog(self)
        dialogo.setWindowTitle("Ejemplares por libro")
        dialogo.resize(640, 420)
        grafico = GraficoPlotly(dialogo)
        QVBoxLayout(dialogo).addWidget(grafico)
        fig = go.Figure(
            go.Bar(
                x=[libro.titulo for libro in lista],
                y=[libro.ejemplares for libro in lista],
                text=[libro.ejemplares for libro in lista],
                marker_color="#3B4CB0",
            )
        )
        fig.update_layout(title="Ejemplares disponibles", template="plotly_white")
        grafico.mostrar(fig)
        dialogo.exec()
