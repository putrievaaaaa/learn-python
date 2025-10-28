
class Siswa :
    def __init__(self, nama, jurusan): # construktor (default yg harus di isi)
        self.nama = nama # atribut nama
        self.jurusan = jurusan # atribut jurusan

    # method => prilaku dari kelas
    def perkenalan(self) :
        print(f"Halo Nama Saya {self.nama} saya dari jurusan {self.jurusan}")

# membuat object (OOP)
siswa1 = Siswa("farhan", "teknologi informasi") # mengisi nama object dan atribut
siswa1.perkenalan() # memeanggil method dari object
siswa2 = Siswa("aji", "farmasi")
siswa2.perkenalan()

print(siswa1.nama)
print(siswa1.jurusan)

# mengubah atribut
siswa1.nama = "ario"
siswa1.perkenalan()

# OOP encapsulation
# => menyembunyikan data (atribut) agar tidak bisa di akses dari luar kelas
# digunakan untuk melindungi data agar tidak sembarangan di ubah dari luar kelas ( class)

class AkunBank :
    # atribut2

    def __init__(self, nama, saldo):
        self.nama = nama # atribut public
        self.__saldo = saldo # atribut privat

 # method setter dan getter
    def setSaldo(self.saldo) :
        self.__saldo = saldo

    def getSaldo(self):
        return self.__saldo
    
    # buat object
    akun1 = AkunBank('herry', 8000)
    akun1.setSaldo(9000)
    print("saldo akun pertama", akun1.getsaldo())

    

    # inheritance = pewarisan
    # kemampuan sebuah kelas untuk mewarisi atribut dan method dari kelas lain(parent)
    # parent class
class hewan:
    def __init__(self, nama):
        self.nama = nama

    def makan(self):
        print(f" {self.nama} Sedang Makan")


# child/anak kelas
class kucing(hewan): #mewarisi sifat hewan
    def suara(self) :
        print(f"{self.nama} meong-meong")

class anjing(hewan):
    def suara(self):
        print(f"{self.nama}")

# membuat object
mimi = kucing("mimi")
mimi.makan()
mimi.suara()




    


