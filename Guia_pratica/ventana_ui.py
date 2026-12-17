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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QFormLayout, QGroupBox,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QMainWindow, QMenuBar, QPushButton, QSizePolicy,
    QSpinBox, QStatusBar, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(735, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.lbl_titulo = QLabel(self.centralwidget)
        self.lbl_titulo.setObjectName(u"lbl_titulo")

        self.verticalLayout.addWidget(self.lbl_titulo)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.grp_registrar = QGroupBox(self.centralwidget)
        self.grp_registrar.setObjectName(u"grp_registrar")
        self.grp_registrar.setMinimumSize(QSize(0, 160))
        self.widget = QWidget(self.grp_registrar)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(30, 20, 241, 114))
        self.formLayout = QFormLayout(self.widget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.txt_titulo = QLineEdit(self.widget)
        self.txt_titulo.setObjectName(u"txt_titulo")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.txt_titulo)

        self.txt_autor = QLineEdit(self.widget)
        self.txt_autor.setObjectName(u"txt_autor")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.txt_autor)

        self.label_3 = QLabel(self.widget)
        self.label_3.setObjectName(u"label_3")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_3)

        self.spn_ejemplares = QSpinBox(self.widget)
        self.spn_ejemplares.setObjectName(u"spn_ejemplares")
        self.spn_ejemplares.setMaximum(100000)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.spn_ejemplares)

        self.btn_registrar = QPushButton(self.widget)
        self.btn_registrar.setObjectName(u"btn_registrar")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.btn_registrar)


        self.horizontalLayout.addWidget(self.grp_registrar)

        self.grp_operacion = QGroupBox(self.centralwidget)
        self.grp_operacion.setObjectName(u"grp_operacion")
        self.grp_operacion.setMinimumSize(QSize(0, 160))
        self.widget1 = QWidget(self.grp_operacion)
        self.widget1.setObjectName(u"widget1")
        self.widget1.setGeometry(QRect(20, 20, 201, 104))
        self.formLayout_2 = QFormLayout(self.widget1)
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.formLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.widget1)
        self.label.setObjectName(u"label")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label)

        self.spn_codigo = QSpinBox(self.widget1)
        self.spn_codigo.setObjectName(u"spn_codigo")
        self.spn_codigo.setMinimum(1)
        self.spn_codigo.setMaximum(9999)

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.LabelRole, self.spn_codigo)

        self.spn_cantidad = QSpinBox(self.widget1)
        self.spn_cantidad.setObjectName(u"spn_cantidad")
        self.spn_cantidad.setMaximum(100000)

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.FieldRole, self.spn_cantidad)

        self.btn_prestar = QPushButton(self.widget1)
        self.btn_prestar.setObjectName(u"btn_prestar")

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.FieldRole, self.btn_prestar)

        self.label_2 = QLabel(self.widget1)
        self.label_2.setObjectName(u"label_2")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.label_2)


        self.horizontalLayout.addWidget(self.grp_operacion)


        self.verticalLayout.addLayout(self.horizontalLayout)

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
        self.tabla.setMinimumSize(QSize(160, 200))
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        self.verticalLayout.addWidget(self.tabla)

        self.btn_grafico = QPushButton(self.centralwidget)
        self.btn_grafico.setObjectName(u"btn_grafico")

        self.verticalLayout.addWidget(self.btn_grafico)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.lbl_titulo.setText(QCoreApplication.translate("MainWindow", u"BIBLIOTECA DE BARRIO", None))
        self.grp_registrar.setTitle(QCoreApplication.translate("MainWindow", u"Registrar", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Ejemplares", None))
        self.btn_registrar.setText(QCoreApplication.translate("MainWindow", u"Registrar", None))
        self.grp_operacion.setTitle(QCoreApplication.translate("MainWindow", u"Prestar", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Codigo", None))
        self.btn_prestar.setText(QCoreApplication.translate("MainWindow", u"Prestar", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Cantidad", None))
        ___qtablewidgetitem = self.tabla.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"Codigo", None))
        ___qtablewidgetitem1 = self.tabla.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Titulo", None))
        ___qtablewidgetitem2 = self.tabla.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Autor", None))
        ___qtablewidgetitem3 = self.tabla.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Ejemplares", None))
        self.btn_grafico.setText(QCoreApplication.translate("MainWindow", u"Ver Grafico", None))
    # retranslateUi

