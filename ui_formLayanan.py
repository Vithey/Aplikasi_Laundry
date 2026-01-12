# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formLayanan.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(803, 660)
        self.tblLayanan = QTableWidget(Form)
        if (self.tblLayanan.columnCount() < 6):
            self.tblLayanan.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblLayanan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblLayanan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblLayanan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblLayanan.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tblLayanan.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tblLayanan.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tblLayanan.setObjectName(u"tblLayanan")
        self.tblLayanan.setGeometry(QRect(40, 120, 721, 281))
        self.formLayoutWidget = QWidget(Form)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(40, 420, 541, 211))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.formLayoutWidget)
        self.label.setObjectName(u"label")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label)

        self.label_2 = QLabel(self.formLayoutWidget)
        self.label_2.setObjectName(u"label_2")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.label_2)

        self.label_3 = QLabel(self.formLayoutWidget)
        self.label_3.setObjectName(u"label_3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label_3)

        self.label_4 = QLabel(self.formLayoutWidget)
        self.label_4.setObjectName(u"label_4")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_4)

        self.label_5 = QLabel(self.formLayoutWidget)
        self.label_5.setObjectName(u"label_5")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label_5)

        self.label_6 = QLabel(self.formLayoutWidget)
        self.label_6.setObjectName(u"label_6")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label_6)

        self.lineID = QLineEdit(self.formLayoutWidget)
        self.lineID.setObjectName(u"lineID")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineID)

        self.lineKode = QLineEdit(self.formLayoutWidget)
        self.lineKode.setObjectName(u"lineKode")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lineKode)

        self.lineLayanan = QLineEdit(self.formLayoutWidget)
        self.lineLayanan.setObjectName(u"lineLayanan")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.lineLayanan)

        self.lineWaktu = QLineEdit(self.formLayoutWidget)
        self.lineWaktu.setObjectName(u"lineWaktu")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.lineWaktu)

        self.lineHarga = QLineEdit(self.formLayoutWidget)
        self.lineHarga.setObjectName(u"lineHarga")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.lineHarga)

        self.cmbSatuan = QComboBox(self.formLayoutWidget)
        self.cmbSatuan.addItem("")
        self.cmbSatuan.addItem("")
        self.cmbSatuan.addItem("")
        self.cmbSatuan.setObjectName(u"cmbSatuan")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.cmbSatuan)

        self.btnCari = QPushButton(Form)
        self.btnCari.setObjectName(u"btnCari")
        self.btnCari.setGeometry(QRect(670, 80, 90, 29))
        self.lineCari = QLineEdit(Form)
        self.lineCari.setObjectName(u"lineCari")
        self.lineCari.setGeometry(QRect(40, 80, 611, 28))
        self.verticalLayoutWidget = QWidget(Form)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(600, 420, 160, 139))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.btnSimpan = QPushButton(self.verticalLayoutWidget)
        self.btnSimpan.setObjectName(u"btnSimpan")

        self.verticalLayout.addWidget(self.btnSimpan)

        self.btnEdit = QPushButton(self.verticalLayoutWidget)
        self.btnEdit.setObjectName(u"btnEdit")

        self.verticalLayout.addWidget(self.btnEdit)

        self.btnHapus = QPushButton(self.verticalLayoutWidget)
        self.btnHapus.setObjectName(u"btnHapus")

        self.verticalLayout.addWidget(self.btnHapus)

        self.pushButton = QPushButton(self.verticalLayoutWidget)
        self.pushButton.setObjectName(u"pushButton")

        self.verticalLayout.addWidget(self.pushButton)

        self.label_7 = QLabel(Form)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(40, 20, 261, 51))
        font = QFont()
        font.setFamilies([u"Segoe UI"])
        font.setPointSize(20)
        font.setBold(True)
        self.label_7.setFont(font)

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        ___qtablewidgetitem = self.tblLayanan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"ID", None));
        ___qtablewidgetitem1 = self.tblLayanan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Kode", None));
        ___qtablewidgetitem2 = self.tblLayanan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Nama_Layanan", None));
        ___qtablewidgetitem3 = self.tblLayanan.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Satuan", None));
        ___qtablewidgetitem4 = self.tblLayanan.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("Form", u"Estimasi_waktu", None));
        ___qtablewidgetitem5 = self.tblLayanan.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("Form", u"Harga", None));
        self.label.setText(QCoreApplication.translate("Form", u"ID Layanan", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Harga", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Nama Layanan", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Kode Layanan", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Estimasi waktu", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"Satuan", None))
        self.cmbSatuan.setItemText(0, QCoreApplication.translate("Form", u"Kg", None))
        self.cmbSatuan.setItemText(1, QCoreApplication.translate("Form", u"Pcs", None))
        self.cmbSatuan.setItemText(2, QCoreApplication.translate("Form", u"Meter", None))

        self.btnCari.setText(QCoreApplication.translate("Form", u"CARI", None))
        self.btnSimpan.setText(QCoreApplication.translate("Form", u"SIMPAN", None))
        self.btnEdit.setText(QCoreApplication.translate("Form", u"EDIT", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"HAPUS", None))
        self.pushButton.setText(QCoreApplication.translate("Form", u"PRINT", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"FORM LAYANAN", None))
    # retranslateUi

