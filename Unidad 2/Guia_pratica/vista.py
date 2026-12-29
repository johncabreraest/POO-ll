from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QMessageBox, QTableWidgetItem


class VistaPaquetes(QMainWindow):
    def __init__(self):
        super().__init__()
        ui_path = Path(__file__).with_name("ventana.ui")
        uic.loadUi(str(ui_path), self)

    def datos_registro(self):
        destino = self.txt_destino.text()
        precio_texto = self.txt_precio.text().strip()
        cupos = self.spn_cupos.value()
        try:
            precio = float(precio_texto)
        except ValueError:
            raise ValueError("Ingrese un precio numérico válido.")
        return destino, precio, cupos

    def datos_reserva(self):
        codigo = self.spn_codigo_reserva.value()
        cantidad = self.spn_cantidad_reserva.value()
        return codigo, cantidad

    def mostrar_tabla(self, paquetes):
        self.tabla.setRowCount(0)
        for fila, p in enumerate(paquetes):
            self.tabla.insertRow(fila)
            valores = [
                str(p.codigo),
                p.destino,
                f"{p.precio:.2f}",
                str(p.cupos),
            ]
            for col, val in enumerate(valores):
                self.tabla.setItem(fila, col, QTableWidgetItem(val))

    def limpiar_registro(self):
        self.txt_destino.clear()
        self.txt_precio.clear()
        self.spn_cupos.setValue(1)
        self.txt_destino.setFocus()

    def mostrar_info(self, mensaje: str):
        QMessageBox.information(self, "Paquetes", mensaje)

    def mostrar_error(self, mensaje: str):
        QMessageBox.warning(self, "Error", mensaje)

    def confirmar(self, mensaje: str) -> bool:
        respuesta = QMessageBox.question(
            self,
            "Confirmar",
            mensaje,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        return respuesta == QMessageBox.StandardButton.Yes
