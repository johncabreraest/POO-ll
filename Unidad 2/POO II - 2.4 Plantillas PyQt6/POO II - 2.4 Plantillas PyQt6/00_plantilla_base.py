# Plantilla base · PyQt6 · POO II · TEC Azuay
# Copie este archivo para los retos o para un ejercicio nuevo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QTextEdit, QComboBox, QCheckBox,
                             QRadioButton, QPushButton, QButtonGroup,
                             QTableWidget, QTableWidgetItem, QMessageBox,
                             QVBoxLayout, QHBoxLayout, QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Mi ventana")
ventana.resize(650, 750)
contenedor = QWidget()
columna = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree los componentes
# 2. Agréguelos a la columna (addWidget) o meta otros layouts (addLayout)
# 3. Escriba las funciones y conéctelas con clicked.connect(funcion)

lbl_titulo = QLabel("Sistema de registro de personas")
columna.addWidget(lbl_titulo)
formulario = QFormLayout()

txt_nombre = QLineEdit()
txt_apellido = QLineEdit()
txt_cedula = QLineEdit()
txt_direccion = QTextEdit()
txt_direccion.setFixedHeight(80)
txt_direccion.setPlaceholderText("Ingrese su dirección aquí...")

btn_guardar = QPushButton("Guardar")
btn_limpiar = QPushButton("Limpiar")

rb_Masculino = QRadioButton("Masculino")
rb_Femenino = QRadioButton("Femenino")
grupo_genero = QButtonGroup()
grupo_genero.addButton(rb_Masculino)
grupo_genero.addButton(rb_Femenino)

chk_aceptar = QCheckBox("Acepto los términos y condiciones")
fila_genero = QHBoxLayout()

cmbx_estadocivil = QComboBox()
cmbx_estadocivil.addItems(["Seleccione uno...", "Soltero", "Casado", "Divorciado", "Viudo"])

tabla = QTableWidget(0, 6)
tabla.setHorizontalHeaderLabels(["N.°", "Nombre", "Apellido", "Cédula", "Estado Civil", "Género"])


def obtener_genero() -> str:
    if rb_Femenino.isChecked():
        return "Femenino"
    if rb_Masculino.isChecked():
        return "Masculino"
    return "No especificado"


def revisar():
    genero = obtener_genero()
    if genero in ("Femenino", "Masculino"):
        print(f"Genero: {genero}")


def agregar_a_tabla():
    fila = tabla.rowCount()
    tabla.insertRow(fila)
    direccion_limpia = " ".join(txt_direccion.toPlainText().splitlines()).strip()

    tabla.setItem(fila, 0, QTableWidgetItem(str(fila + 1)))
    tabla.setItem(fila, 1, QTableWidgetItem(txt_nombre.text().strip()))
    tabla.setItem(fila, 2, QTableWidgetItem(txt_apellido.text().strip()))
    tabla.setItem(fila, 3, QTableWidgetItem(txt_cedula.text().strip()))
    tabla.setItem(fila, 4, QTableWidgetItem(direccion_limpia))
    tabla.setItem(fila, 5, QTableWidgetItem(cmbx_estadocivil.currentText()))
    tabla.setItem(fila, 6, QTableWidgetItem(obtener_genero()))



def guardar():
    print("nombre:", txt_nombre.text())
    print("apellido:", txt_apellido.text())
    print("cedula:", txt_cedula.text())
    print("direccion:", txt_direccion.toPlainText())
    print("estadocivil:", cmbx_estadocivil.currentText())
    revisar()
    print("acepta_terminos:", chk_aceptar.isChecked())

    agregar_a_tabla()
    limpiar()
    QMessageBox.information(ventana, "Guardado", "Se han guardado todos los datos del formulario.")


def limpiar():
    txt_nombre.clear()
    txt_apellido.clear()
    txt_cedula.clear()
    txt_direccion.clear()
    cmbx_estadocivil.setCurrentIndex(0)

    chk_aceptar.setChecked(False)
    grupo_genero.setExclusive(False)
    rb_Masculino.setChecked(False)
    rb_Femenino.setChecked(False)
    grupo_genero.setExclusive(True)


btn_guardar.clicked.connect(guardar)
btn_limpiar.clicked.connect(limpiar)

fila_genero.addWidget(rb_Masculino)
fila_genero.addWidget(rb_Femenino)

formulario.addRow("Nombre:", txt_nombre)
formulario.addRow("Apellido:", txt_apellido)
formulario.addRow("Cédula:", txt_cedula)
formulario.addRow("Dirección:", txt_direccion)
formulario.addRow("Estado Civil:", cmbx_estadocivil)
formulario.addRow("Género:", fila_genero)

columna.addLayout(formulario)
columna.addWidget(chk_aceptar)

fila_botones = QHBoxLayout()
fila_botones.addWidget(btn_guardar)
fila_botones.addWidget(btn_limpiar)
columna.addLayout(fila_botones)

columna.addWidget(tabla)
# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
