from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from ui_formPelanggan import Ui_Form

class formPelanggan (QWidget):
    def __init__(self):
        super().__init__(parent=None);
        filenya=QFile('formPelanggan.ui')
        filenya.open(QFile.ReadOnly)
        muatFile=QUiLoader()
        self.formPelanggan = muatFile.load(filenya, self)
