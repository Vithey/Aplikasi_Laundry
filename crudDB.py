import mysql.connector
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table

class crudLaundry:
    def __init__(self):
        self.koneksi = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='laundry'
        )

    #fungsi form layanan
    def simpanLayanan(self,id, kd, nm, st, est, hrg ):
        cekkursor = self.koneksi.cursor()
        cekkursor.execute("INSERT INTO jenis_layanan (id_jenis_layanan,kode_layanan,nama_layanan, satuan, estimasi_waktu, harga) VALUES (%s,%s,%s,%s,%s,%s)",
        (id, kd, nm, st, hrg, est))
        self.koneksi.commit()
        cekkursor.close()

    def dataLayanan(self):
        cekkursor=self.koneksi.cursor(dictionary=True)
        cekkursor.execute("select * from jenis_layanan order by ID_jenis_layanan asc")
        return cekkursor.fetchall()

    #fungsi form Pengguna
    def simpanPengguna(self,id,nm,email,usn,pw,lv):
        cekkursor = self.koneksi.cursor()
        cekkursor.execute("INSERT INTO jenis_layanan (id_jenis_layanan, kode_layanan, nama_layanan, satuan, estimasi_waktu, harga) VALUES (%s, %s, %s, %s, %s, %s)",
        (id,nm,email,usn,pw,lv))
        self.koneksi.commit()
        cekkursor.close()
