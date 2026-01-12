# This Python file uses the following encoding: utf-8
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from ui_formLayanan import Ui_Form
from crudDB import crudLaundry

class formLayanan(QWidget):
    def __init__(self):
        super().__init__(parent=None);
        filenya=QFile('formLayanan.ui')
        filenya.open(QFile.ReadOnly)
        muatFile=QUiLoader()
        self.mycrud=crudLaundry()


        self.formLayanan = muatFile.load(filenya, self)
        self.formLayanan.btnSimpan.clicked.connect(self.doSimpan)

    def doSimpan(self):
        id = self.formLayanan.lineID.text()
        kode = self.formLayanan.lineKode.text()
        nama = self.formLayanan.lineLayanan.text()
        satuan = self.formLayanan.cmbSatuan.currentText()
        harga = self.formLayanan.lineHarga.text()
        estimasi = self.formLayanan.lineWaktu.text()

        self.mycrud.simpanLayanan(id,kode,nama,satuan,harga,estimasi)
        self.tampilDataLayanan()
        QMessageBox.information(None,"informasi","Data Berhasil di Simpan")

    def tampilDataLayanan(self):
        self.formLayanan.tblLayanan.setRowCount(0)
        data=self.mycrud.dataLayanan()

        for i, baris in enumerate(data):
            self.formLayanan.tblLayanan.insertRow(i)
            self.formLayanan.tblLayanan.setItem(i, 0, QTableWidgetItem(str(baris["id_jenis_layanan"])))
            self.formLayanan.tblLayanan.setItem(i, 1, QTableWidgetItem(str(baris["kode_layanan"])))
            self.formLayanan.tblLayanan.setItem(i, 2, QTableWidgetItem(str(baris["nama_layanan"])))
            self.formLayanan.tblLayanan.setItem(i, 3, QTableWidgetItem(str(baris["satuan"])))
            self.formLayanan.tblLayanan.setItem(i, 4, QTableWidgetItem(str(baris["estimasi_waktu"])))
            self.formLayanan.tblLayanan.setItem(i, 5, QTableWidgetItem(str(baris["harga"])))
