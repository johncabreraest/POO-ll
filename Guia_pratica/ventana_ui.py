# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ventana.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QGroupBox, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QMenuBar,
    QPushButton, QSizePolicy, QSpinBox, QStatusBar,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_PAQUETES_TURISTICOS(object):
    def setupUi(self, PAQUETES_TURISTICOS):
        if not PAQUETES_TURISTICOS.objectName():
            PAQUETES_TURISTICOS.setObjectName(u"PAQUETES_TURISTICOS")
        PAQUETES_TURISTICOS.resize(746, 513)
        self.centralwidget = QWidget(PAQUETES_TURISTICOS)
        self.centralwidget.setObjectName(u"centralwidget")
        self.tabla = QTableWidget(self.centralwidget)
        if (self.tabla.columnCount() < 4):
            self.tabla.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabla.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tabla.setObjectName(u"tabla")
        self.tabla.setGeometry(QRect(170, 240, 401, 164))
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.btn_grafico = QPushButton(self.centralwidget)
        self.btn_grafico.setObjectName(u"btn_grafico")
        self.btn_grafico.setGeometry(QRect(10, 420, 721, 26))
        self.grp_reservar = QGroupBox(self.centralwidget)
        self.grp_reservar.setObjectName(u"grp_reservar")
        self.grp_reservar.setGeometry(QRect(470, 20, 231, 181))
        self.grp_reservar.setStyleSheet(u"border-color: rgb(85, 85, 255);")
        self.label_4 = QLabel(self.grp_reservar)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(20, 30, 80, 16))
        self.label_5 = QLabel(self.grp_reservar)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(130, 30, 94, 16))
        self.btn_reservar = QPushButton(self.grp_reservar)
        self.btn_reservar.setObjectName(u"btn_reservar")
        self.btn_reservar.setGeometry(QRect(130, 140, 91, 26))
        self.spn_codigo_reserva = QSpinBox(self.grp_reservar)
        self.spn_codigo_reserva.setObjectName(u"spn_codigo_reserva")
        self.spn_codigo_reserva.setGeometry(QRect(20, 60, 80, 26))
        self.spn_codigo_reserva.setMinimum(1)
        self.spn_codigo_reserva.setMaximum(10000)
        self.spn_cantidad_reserva = QSpinBox(self.grp_reservar)
        self.spn_cantidad_reserva.setObjectName(u"spn_cantidad_reserva")
        self.spn_cantidad_reserva.setGeometry(QRect(130, 60, 91, 26))
        self.grp_registrar = QGroupBox(self.centralwidget)
        self.grp_registrar.setObjectName(u"grp_registrar")
        self.grp_registrar.setGeometry(QRect(9, 18, 431, 181))
        self.grp_registrar.setStyleSheet(u"border-color: rgb(85, 85, 255);")
        self.txt_precio = QLineEdit(self.grp_registrar)
        self.txt_precio.setObjectName(u"txt_precio")
        self.txt_precio.setGeometry(QRect(6, 40, 118, 26))
        self.spn_cupos = QSpinBox(self.grp_registrar)
        self.spn_cupos.setObjectName(u"spn_cupos")
        self.spn_cupos.setGeometry(QRect(6, 100, 86, 26))
        self.spn_cupos.setMinimum(1)
        self.spn_cupos.setMaximum(100000)
        self.btn_registrar = QPushButton(self.grp_registrar)
        self.btn_registrar.setObjectName(u"btn_registrar")
        self.btn_registrar.setGeometry(QRect(260, 140, 141, 26))
        self.label_3 = QLabel(self.grp_registrar)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(6, 78, 34, 16))
        self.txt_destino = QLineEdit(self.grp_registrar)
        self.txt_destino.setObjectName(u"txt_destino")
        self.txt_destino.setGeometry(QRect(130, 40, 271, 26))
        self.label_2 = QLabel(self.grp_registrar)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(130, 18, 41, 16))
        self.label = QLabel(self.grp_registrar)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(6, 18, 33, 16))
        PAQUETES_TURISTICOS.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(PAQUETES_TURISTICOS)
        self.menubar.setObjectName(u"menubar")
        PAQUETES_TURISTICOS.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(PAQUETES_TURISTICOS)
        self.statusbar.setObjectName(u"statusbar")
        PAQUETES_TURISTICOS.setStatusBar(self.statusbar)

        self.retranslateUi(PAQUETES_TURISTICOS)

        QMetaObject.connectSlotsByName(PAQUETES_TURISTICOS)
    # setupUi

    def retranslateUi(self, PAQUETES_TURISTICOS):
        PAQUETES_TURISTICOS.setWindowTitle(QCoreApplication.translate("PAQUETES_TURISTICOS", u"PAQUETES TURISTICOS", None))
        ___qtablewidgetitem = self.tabla.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("PAQUETES_TURISTICOS", u"Codigo", None))
        ___qtablewidgetitem1 = self.tabla.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("PAQUETES_TURISTICOS", u"Destino", None))
        ___qtablewidgetitem2 = self.tabla.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("PAQUETES_TURISTICOS", u"Precio", None))
        ___qtablewidgetitem3 = self.tabla.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("PAQUETES_TURISTICOS", u"Cupos", None))
        self.btn_grafico.setText(QCoreApplication.translate("PAQUETES_TURISTICOS", u"Ver Grafico", None))
        self.grp_reservar.setTitle(QCoreApplication.translate("PAQUETES_TURISTICOS", u"Reservar", None))
        self.label_4.setText(QCoreApplication.translate("PAQUETES_TURISTICOS", u"Codigo reserva", None))
        self.label_5.setText(QCoreApplication.translate("PAQUETES_TURISTICOS", u"Cantidad reservas", None))
        self.btn_reservar.setText(QCoreApplication.translate("PAQUETES_TURISTICOS", u"Reservar", None))
        self.grp_registrar.setTitle(QCoreApplication.translate("PAQUETES_TURISTICOS", u"Registrar", None))
        self.btn_registrar.setText(QCoreApplication.translate("PAQUETES_TURISTICOS", u"Registrar", None))
        self.label_3.setText(QCoreApplication.translate("PAQUETES_TURISTICOS", u"Cupos", None))
        self.label_2.setText(QCoreApplication.translate("PAQUETES_TURISTICOS", u"Destino", None))
        self.label.setText(QCoreApplication.translate("PAQUETES_TURISTICOS", u"Precio", None))
    # retranslateUi

