# Latihan 1
print()
nama = "farhan"
umur = 30
tinggi = 167.5
print("Nama Saya :", nama)
print("Umur Saya :", umur)
print("Tinggi saya :", tinggi)

# Latihan 2 Type Data
print()
teks = "Belajar Python"
bil_bulat = 150
bil_desimal = 3.14
is_active = True

print(type(teks))
print(type(bil_bulat))
print(type(bil_desimal))
print(type(is_active))

# Latihan 3 = string dan string format
print()

nama_depan = "ani"
nama_belakang = "sari"
nama_lengkap = f"{nama_depan} {nama_belakang}"
print("Nama Lengkap Saya :", nama_lengkap)

# Latihan 4 = Control Flow
print()

angka = int(input("Masukkan angka :"))

hasil = angka % 2
# if else
if hasil == 0:
    print("angka ini Genap")
else:
    print("angka ini Ganjil")

    print()

    for i in range(1,6):
        print(i)

print()

i = 1
while i <= 5:
    print(i)
    i = i+1
            
print()

class Buku:
    def __init__(self, judul, penulis, tahun): # hint judul, penulis, tahun
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info_buku(self):
        print(f"Buku ini berjudul : {self.judul} Oleh {self.penulis}, Tahun {self.tahun}")

buku1 = Buku("Laskar Pelangi", "Andrea Hirata", 2007)
buku2 = Buku("Mindset", "Jordan", 2012)
print()
buku1.info_buku()
buku2.info_buku()



        