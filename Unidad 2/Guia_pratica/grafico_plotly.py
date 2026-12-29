import plotly.graph_objects as go
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QVBoxLayout, QWidget
from PyQt6.QtWebEngineWidgets import QWebEngineView

_ventanas_abiertas = []


class GraficoPlotly(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Cupos por paquete")
        self.resize(780, 500)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self.vista_web = QWebEngineView(self)
        layout.addWidget(self.vista_web)

    def mostrar(self, fig):
        html = fig.to_html(include_plotlyjs="cdn")
        self.vista_web.setHtml(html)


def mostrar_grafico_cupos(paquetes):
    destinos = [f"{p.codigo} - {p.destino}" for p in paquetes]
    cupos = [p.cupos for p in paquetes]

    fig = go.Figure(
        data=[
            go.Bar(
                x=destinos,
                y=cupos,
                text=cupos,
                textposition="outside",
            )
        ]
    )
    fig.update_layout(
        title="Cupos disponibles por paquete",
        xaxis_title="Paquete",
        yaxis_title="Cupos",
    )

    ventana = GraficoPlotly()
    ventana.mostrar(fig)
    _ventanas_abiertas.append(ventana)
    ventana.destroyed.connect(
        lambda: _ventanas_abiertas.remove(ventana) if ventana in _ventanas_abiertas else None
    )
    ventana.show()
