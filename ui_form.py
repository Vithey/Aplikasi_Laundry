# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setEnabled(True)
        MainWindow.resize(189, 127)
        self.actionTRANSAKSI = QAction(MainWindow)
        self.actionTRANSAKSI.setObjectName(u"actionTRANSAKSI")
        self.actionLAPORAN = QAction(MainWindow)
        self.actionLAPORAN.setObjectName(u"actionLAPORAN")
        self.actionPENGGUNA = QAction(MainWindow)
        self.actionPENGGUNA.setObjectName(u"actionPENGGUNA")
        self.actionEXIT = QAction(MainWindow)
        self.actionEXIT.setObjectName(u"actionEXIT")
        self.actionDASHBOARD = QAction(MainWindow)
        self.actionDASHBOARD.setObjectName(u"actionDASHBOARD")
        self.actionDASHBOARD_2 = QAction(MainWindow)
        self.actionDASHBOARD_2.setObjectName(u"actionDASHBOARD_2")
        self.actionDASHBOARD_3 = QAction(MainWindow)
        self.actionDASHBOARD_3.setObjectName(u"actionDASHBOARD_3")
        self.actionBAYAR = QAction(MainWindow)
        self.actionBAYAR.setObjectName(u"actionBAYAR")
        self.actionLAYANAN = QAction(MainWindow)
        self.actionLAYANAN.setObjectName(u"actionLAYANAN")
        self.actionPELANGGAN = QAction(MainWindow)
        self.actionPELANGGAN.setObjectName(u"actionPELANGGAN")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 189, 25))
        self.menu = QMenu(self.menubar)
        self.menu.setObjectName(u"menu")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menu.menuAction())
        self.menu.addAction(self.actionDASHBOARD_3)
        self.menu.addAction(self.actionTRANSAKSI)
        self.menu.addAction(self.actionLAPORAN)
        self.menu.addAction(self.actionPENGGUNA)
        self.menu.addAction(self.actionPELANGGAN)
        self.menu.addAction(self.actionLAYANAN)
        self.menu.addAction(self.actionEXIT)
        self.menu.addSeparator()

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionTRANSAKSI.setText(QCoreApplication.translate("MainWindow", u"TRANSAKSI", None))
        self.actionLAPORAN.setText(QCoreApplication.translate("MainWindow", u"LAPORAN", None))
        self.actionPENGGUNA.setText(QCoreApplication.translate("MainWindow", u"PENGGUNA", None))
        self.actionEXIT.setText(QCoreApplication.translate("MainWindow", u"EXIT", None))
        self.actionDASHBOARD.setText(QCoreApplication.translate("MainWindow", u"DASHBOARD", None))
        self.actionDASHBOARD_2.setText(QCoreApplication.translate("MainWindow", u"DASHBOARD", None))
        self.actionDASHBOARD_3.setText(QCoreApplication.translate("MainWindow", u"DASHBOARD", None))
        self.actionBAYAR.setText(QCoreApplication.translate("MainWindow", u"BAYAR", None))
        self.actionLAYANAN.setText(QCoreApplication.translate("MainWindow", u"LAYANAN", None))
        self.actionPELANGGAN.setText(QCoreApplication.translate("MainWindow", u"PELANGGAN", None))
        self.menu.setTitle(QCoreApplication.translate("MainWindow", u"MENU", None))
    # retranslateUi

