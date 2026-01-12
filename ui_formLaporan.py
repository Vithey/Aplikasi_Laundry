# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formLaporan.ui'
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
from PySide6.QtWidgets import (QApplication, QDateEdit, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(801, 491)
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(30, 30, 161, 41))
        font = QFont()
        font.setPointSize(20)
        font.setBold(True)
        font.setUnderline(True)
        self.label.setFont(font)
        self.btnCari = QPushButton(Form)
        self.btnCari.setObjectName(u"btnCari")
        self.btnCari.setGeometry(QRect(680, 100, 90, 29))
        self.btnPrint = QPushButton(Form)
        self.btnPrint.setObjectName(u"btnPrint")
        self.btnPrint.setGeometry(QRect(570, 150, 90, 29))
        self.tblLaporan = QTableWidget(Form)
        if (self.tblLaporan.columnCount() < 5):
            self.tblLaporan.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblLaporan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblLaporan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblLaporan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblLaporan.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tblLaporan.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tblLaporan.setObjectName(u"tblLaporan")
        self.tblLaporan.setGeometry(QRect(30, 190, 741, 221))
        self.dateEdit = QDateEdit(Form)
        self.dateEdit.setObjectName(u"dateEdit")
        self.dateEdit.setGeometry(QRect(130, 100, 231, 29))
        self.dateEdit_2 = QDateEdit(Form)
        self.dateEdit_2.setObjectName(u"dateEdit_2")
        self.dateEdit_2.setGeometry(QRect(430, 100, 231, 29))
        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(30, 100, 101, 20))
        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(370, 100, 51, 20))
        self.lineTotal = QLineEdit(Form)
        self.lineTotal.setObjectName(u"lineTotal")
        self.lineTotal.setGeometry(QRect(622, 420, 151, 28))
        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(560, 420, 51, 21))
        font1 = QFont()
        font1.setPointSize(10)
        font1.setBold(True)
        self.label_4.setFont(font1)
        self.pushButton = QPushButton(Form)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(680, 150, 90, 29))
        self.label_5 = QLabel(Form)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(30, 160, 261, 20))
        self.label_5.setFont(font1)

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label.setText(QCoreApplication.translate("Form", u"LAPORAN", None))
        self.btnCari.setText(QCoreApplication.translate("Form", u"Tampilkan", None))
        self.btnPrint.setText(QCoreApplication.translate("Form", u"Print", None))
        ___qtablewidgetitem = self.tblLaporan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"No", None));
        ___qtablewidgetitem1 = self.tblLaporan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama_Pelanggan", None));
        ___qtablewidgetitem2 = self.tblLaporan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Layanan", None));
        ___qtablewidgetitem3 = self.tblLaporan.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"New Column", None));
        ___qtablewidgetitem4 = self.tblLaporan.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Nilai", None));
        self.label_2.setText(QCoreApplication.translate("Form", u"Tanggal Awal :", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Akhir :", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Total :", None))
        self.pushButton.setText(QCoreApplication.translate("Form", u"PDF", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"TABEL LAPORAN DATA MASUK", None))
    # retranslateUi

