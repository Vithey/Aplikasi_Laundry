# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader

class formDashboard(QWidget):
    def __init__(self):
        super().__init__(parent=None);
        filenya=QFile('formDashboard.ui')
        filenya.open(QFile.ReadOnly)
        muatFile=QUiLoader()
        self.formTransaksi = muatFile.load(filenya, self)
