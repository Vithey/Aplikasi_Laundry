from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from ui_formPengguna import QWidget
from crudDB import crudLaundry

class formPengguna(QWidget):
    def __init__(self):
        super().__init__(parent=None);
        filenya=QFile('formPengguna.ui')
        filenya.open(QFile.ReadOnly)
        muatFile=QUiLoader()
        self.formPengguna = muatFile.load(filenya, self)
        self.formPengguna.btnSimpan.clicked.connect(self.doSimpan)


    #fungsi
    def doSimpan (self):
        kode = self.formPengguna.txt_kode.text()
        nama = self.formPengguna.txt_nama_layanan.text()
        nama = self.formPengguna.txt_nama_layanan.text()
        harga = self.formPengguna.txt_harga.text()
        estimasi = self.formPengguna.txt_estimasi.text()
        level = self.formPengguna.cmbLevel.currentText() # Jika pakai ComboBox
