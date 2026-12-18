"""Vista: solo componentes. No decide nada."""
from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QFormLayout, QLabel,
    QLineEdit, QComboBox, QSpinBox, QDateEdit, QRadioButton, QCheckBox, QPushButton, QTableWidget,
    QTableWidgetItem, QMessageBox, QHeaderView)
from PyQt6.QtCore import QDate

class Ventana(QMainWindow):
    def __init__(self, productos):
        super().__init__()
        self.setWindowTitle("Papelería Azuay - Registro")
        self.resize(760, 520)
        self.txt_comprador = QLineEdit(); self.txt_comprador.setPlaceholderText("Nombre del comprador")
        self.cmb_artículo = QComboBox(); self.cmb_artículo.addItems(productos)
        self.spn_cantidad = QSpinBox(); self.spn_cantidad.setRange(1, 20)
        self.fecha = QDateEdit(); self.fecha.setCalendarPopup(True)
        self.fecha.setDisplayFormat("dd/MM/yyyy"); self.fecha.setDate(QDate.currentDate())
        self.rdb_1 = QRadioButton("Retira en local"); self.rdb_1.setChecked(True)
        self.rdb_2 = QRadioButton("Entrega a domicilio")
        self.chk_frecuente = QCheckBox("Socio estudiante (10 % de descuento)")
        modos = QHBoxLayout(); modos.addWidget(self.rdb_1); modos.addWidget(self.rdb_2)
        form = QFormLayout()
        form.addRow("Comprador:", self.txt_comprador)
        form.addRow("Artículo:", self.cmb_artículo)
        form.addRow("Cantidad:", self.spn_cantidad)
        form.addRow("Fecha:", self.fecha)
        form.addRow("Modalidad:", modos)
        form.addRow("", self.chk_frecuente)
        self.btn_agregar = QPushButton("Agregar")
        self.btn_eliminar = QPushButton("Eliminar fila")
        self.btn_limpiar = QPushButton("Limpiar")
        botones = QHBoxLayout()
        for b in (self.btn_agregar, self.btn_eliminar, self.btn_limpiar):
            botones.addWidget(b)
        self.tabla = QTableWidget(0, 6)
        self.tabla.setHorizontalHeaderLabels(["Comprador", "Artículo", "Cant.", "Fecha", "Modalidad", "Subtotal"])
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.lbl_total = QLabel("Total: $0.00")
        self.lbl_total.setStyleSheet("font-size: 16px; font-weight: bold;")
        caja = QVBoxLayout()
        caja.addLayout(form); caja.addLayout(botones); caja.addWidget(self.tabla); caja.addWidget(self.lbl_total)
        contenedor = QWidget(); contenedor.setLayout(caja)
        self.setCentralWidget(contenedor)

    # --- lectura de datos ---
    def datos(self):
        modo = self.rdb_1.text() if self.rdb_1.isChecked() else self.rdb_2.text()
        return (self.txt_comprador.text(), self.cmb_artículo.currentText(), self.spn_cantidad.value(),
                self.fecha.date().toString("dd/MM/yyyy"), modo, self.chk_frecuente.isChecked())

    def fila_seleccionada(self):
        return self.tabla.currentRow()

    # --- mostrar resultados ---
    def agregar_fila(self, valores):
        fila = self.tabla.rowCount()
        self.tabla.insertRow(fila)
        for col, v in enumerate(valores):
            self.tabla.setItem(fila, col, QTableWidgetItem(str(v)))

    def quitar_fila(self, fila):
        self.tabla.removeRow(fila)

    def mostrar_total(self, total):
        self.lbl_total.setText(f"Total: ${total:.2f}")

    def limpiar(self):
        self.txt_comprador.clear(); self.cmb_artículo.setCurrentIndex(0); self.spn_cantidad.setValue(1)
        self.rdb_1.setChecked(True); self.chk_frecuente.setChecked(False); self.txt_comprador.setFocus()

    def error(self, mensaje):
        QMessageBox.warning(self, "Revise los datos", mensaje)

    def confirmar(self, mensaje):
        r = QMessageBox.question(self, "Confirmar", mensaje,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No)
        return r == QMessageBox.StandardButton.Yes
