# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formBayar.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QApplication, QFormLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(571, 552)
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(90, 310, 401, 151))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QLabel(self.formLayoutWidget)
        self.label_2.setObjectName(u"label_2")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_2)

        self.label_3 = QLabel(self.formLayoutWidget)
        self.label_3.setObjectName(u"label_3")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_3)

        self.label_4 = QLabel(self.formLayoutWidget)
        self.label_4.setObjectName(u"label_4")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_4)

        self.label_5 = QLabel(self.formLayoutWidget)
        self.label_5.setObjectName(u"label_5")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_5)

        self.lineKode = QLineEdit(self.formLayoutWidget)
        self.lineKode.setObjectName(u"lineKode")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineKode)

        self.lineHarga = QLineEdit(self.formLayoutWidget)
        self.lineHarga.setObjectName(u"lineHarga")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lineHarga)

        self.lineJumlah = QLineEdit(self.formLayoutWidget)
        self.lineJumlah.setObjectName(u"lineJumlah")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.lineJumlah)

        self.lineTotal = QLineEdit(self.formLayoutWidget)
        self.lineTotal.setObjectName(u"lineTotal")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.lineTotal)

        self.pushButton = QPushButton(Form)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(50, 480, 90, 29))
        self.btnSimpan = QPushButton(Form)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(260, 480, 90, 29))
        self.pushButton_3 = QPushButton(Form)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setGeometry(QRect(160, 480, 90, 29))
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(180, 20, 231, 71))
        font = QFont()
        font.setPointSize(20)
        font.setBold(True)
        font.setItalic(True)
        self.label.setFont(font)
        self.tableBayar = QTableWidget(Form)
        if (self.tableBayar.columnCount() < 4):
            self.tableBayar.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableBayar.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableBayar.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableBayar.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableBayar.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        if (self.tableBayar.rowCount() < 1):
            self.tableBayar.setRowCount(1)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableBayar.setVerticalHeaderItem(0, __qtablewidgetitem4)
        self.tableBayar.setObjectName(u"tableBayar")
        self.tableBayar.setGeometry(QRect(50, 100, 461, 192))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"KODE", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"TOTAL", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"JUMLAH", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"HARGA", None))
        self.pushButton.setText(QCoreApplication.translate("Form", u"PushButton", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.pushButton_3.setText(QCoreApplication.translate("Form", u"PushButton", None))
        self.label.setText(QCoreApplication.translate("Form", u"FORM BAYAR", None))
        ___qtablewidgetitem = self.tableBayar.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"KODE", None));
        ___qtablewidgetitem1 = self.tableBayar.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"HARGA", None));
        ___qtablewidgetitem2 = self.tableBayar.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"JUMLAH", None));
        ___qtablewidgetitem3 = self.tableBayar.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"TOTAL", None));
    # retranslateUi

