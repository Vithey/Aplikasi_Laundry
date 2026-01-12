# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formDashboard.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QLabel, QSizePolicy,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.setEnabled(True)
        Form.resize(1001, 383)
        Form.setAutoFillBackground(False)
        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(120, 50, 221, 51))
        font = QFont()
        font.setPointSize(20)
        font.setBold(True)
        font.setUnderline(True)
        self.label_4.setFont(font)
        self.gridLayoutWidget = QWidget(Form)
        self.gridLayoutWidget.setObjectName(u"gridLayoutWidget")
        self.gridLayoutWidget.setGeometry(QRect(120, 120, 767, 201))
        self.gridLayout = QGridLayout(self.gridLayoutWidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.gridLayoutWidget)
        self.label.setObjectName(u"label")
        font1 = QFont()
        font1.setPointSize(22)
        self.label.setFont(font1)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.label, 0, 1, 1, 1)

        self.label_3 = QLabel(self.gridLayoutWidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setFont(font1)
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.label_3, 0, 0, 1, 1)

        self.lblProses = QLabel(self.gridLayoutWidget)
        self.lblProses.setObjectName(u"lblProses")
        font2 = QFont()
        font2.setPointSize(22)
        font2.setBold(True)
        self.lblProses.setFont(font2)
        self.lblProses.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.lblProses.setMidLineWidth(3)
        self.lblProses.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lblProses.setMargin(0)

        self.gridLayout.addWidget(self.lblProses, 1, 1, 1, 1)

        self.lblTransaksiSelesai = QLabel(self.gridLayoutWidget)
        self.lblTransaksiSelesai.setObjectName(u"lblTransaksiSelesai")
        self.lblTransaksiSelesai.setFont(font2)
        self.lblTransaksiSelesai.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.lblTransaksiSelesai.setMidLineWidth(3)
        self.lblTransaksiSelesai.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lblTransaksiSelesai.setMargin(0)

        self.gridLayout.addWidget(self.lblTransaksiSelesai, 1, 0, 1, 1)

        self.label_2 = QLabel(self.gridLayoutWidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setFont(font1)
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.label_2, 0, 2, 1, 1)

        self.lblTransaksiMasuk = QLabel(self.gridLayoutWidget)
        self.lblTransaksiMasuk.setObjectName(u"lblTransaksiMasuk")
        self.lblTransaksiMasuk.setFont(font2)
        self.lblTransaksiMasuk.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.lblTransaksiMasuk.setMidLineWidth(3)
        self.lblTransaksiMasuk.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lblTransaksiMasuk.setMargin(0)

        self.gridLayout.addWidget(self.lblTransaksiMasuk, 1, 2, 1, 1)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"DASHBOARD", None))
        self.label.setText(QCoreApplication.translate("Form", u"Dalam Proses", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Transaksi Selesai", None))
        self.lblProses.setText(QCoreApplication.translate("Form", u"0", None))
        self.lblTransaksiSelesai.setText(QCoreApplication.translate("Form", u"0", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Traksaksi Masuk", None))
        self.lblTransaksiMasuk.setText(QCoreApplication.translate("Form", u"0", None))
    # retranslateUi

