from PyQt6.QtWidgets import QWidget, QVBoxLayout
from PyQt6.QtWebEngineWidgets import QWebEngineView


class GraficoPlotly(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self.vista_web = QWebEngineView(self)
        layout.addWidget(self.vista_web)

    def mostrar(self, fig):
        html = fig.to_html(include_plotlyjs="cdn")
        self.vista_web.setHtml(html)
