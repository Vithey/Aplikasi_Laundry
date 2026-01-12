# This Python file uses the following encoding: utf-8
import sys
import os
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from PySide6.QtWidgets import QApplication, QMainWindow,QMessageBox

# Important:
# You need to run the following command to generate the ui_form.py file
#     pyside6-uic form.ui -o ui_form.py, or
#     pyside2-uic form.ui -o ui_form.py
from ui_form import Ui_MainWindow
from transaksi import formTransaksi
from laporan import formLaporan
from dashboard import formDashboard
from pengguna import formPengguna
from layanan import formLayanan
from pelanggan import formPelanggan

#uji coding : formBayar
from bayar import formBayar

class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Load UI Utama
        filenya = QFile('form.ui')
        filenya.open(QFile.ReadOnly)
        muatFile = QUiLoader()
        self.formUtama = muatFile.load(filenya, self)
        filenya.close() # Tutup file setelah diload
        if self.formUtama:
            self.setCentralWidget(self.formUtama)
            self.resize(self.formUtama.size())

        if hasattr(self.formUtama, 'menuBar'):
            self.setMenuBar(self.formUtama.menuBar())
            # Hubungkan semua menu (Action Bar)
            self.hubungkanAction()

    # Penghubung action form
        # Set Central Widget agar tampilan form.ui muncul di window ini
        if self.formUtama:
            self.setCentralWidget(self.formUtama)
            # Tambahkan ini agar ukuran window mengikuti hasil desain UI Anda
            self.resize(self.formUtama.size())
        # Event Connection

    def hubungkanAction(self):
        try:
            #ujicoding buka form bayar
            self.formUtama.actionBAYAR.triggered.connect(self.bukaBayar)

            # Menu TRANSAKSI
            self.formUtama.actionTRANSAKSI.triggered.connect(self.bukaTransaksi)
            # Menu DASHBOARD
            self.formUtama.actionDASHBOARD_3.triggered.connect(self.bukaDashboard)
            # Menu LAPORAN
            self.formUtama.actionLAPORAN.triggered.connect(self.bukaLaporan)
            # Menu PENGGUNA
            self.formUtama.actionPENGGUNA.triggered.connect(self.bukaPengguna)
            #MENU PELANGGAN
            self.formUtama.actionPELANGGAN.triggered.connect(self.bukaPelanggan)
            # Menu
            self.formUtama.actionLAYANAN.triggered.connect(self.bukaLayanan)
            # Menu EXIT
            self.formUtama.actionEXIT.triggered.connect(self.close)

        except AttributeError as e:
            print(f"Peringatan: Salah satu Object Name menu tidak cocok! Error: {e}")

    # --- FUNGSI UNTUK TIAP ACTION ---
    def bukaDashboard(self):
        print("Membuka Dashboard...")
        # Tambahkan logika atau panggil class Dashboard di sini
        self.jendela_dashboard = formDashboard()
        self.jendela_dashboard.show()

    def bukaTransaksi(self):
        print("Membuka Transaksi...")
        self.jendela_transaksi = formTransaksi()
        self.jendela_transaksi.show()

    def bukaLaporan(self):
        print("Membuka Laporan...")
        self.jendela_laporan = formLaporan()
        self.jendela_laporan.show()

    def bukaPengguna(self):
        print("Membuka Manajemen Pengguna...")
        self.jendela_pengguna = formPengguna()
        self.jendela_pengguna.show()

    def bukaPelanggan(self):
        print("Membuka Manajemen Pelanggan...")
        self.jendela_pelanggan = formPelanggan()
        self.jendela_pelanggan.show()

    def bukaLayanan(self):
        print("Membuka Layanan...")
        self.jendela_Layanan = formLayanan()
        self.jendela_Layanan.show()

    #uji coding
    def bukaBayar(self):
        print("Membka form bayar")
        self.jendela_bayar = formBayar()
        self.jendela_bayar.show()

    def closeEvent(self, event):
        """Konfirmasi saat ingin keluar dari aplikasi"""
        reply = QMessageBox.question(self, 'Konfirmasi Keluar',
        "Apakah Anda yakin ingin menutup aplikasi?",
        QMessageBox.Yes | QMessageBox.No, QMessageBox.No)



if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = MainWindow()
    widget.show()
    sys.exit(app.exec())
