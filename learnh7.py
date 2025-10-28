# latihan 1
nama = "farhan"
umur = 30
tinggi = 160.5

print("Nama Saya : ", nama)
print("Umur Saya : ", umur)
print("tinggi", tinggi)


# Latihan 2
teks = "Belajar Python"
bil_bulat = 150
bil_desimal = 3.14
is_active = True
print(type(teks))
print(type(bil_bulat))
print(type(bil_desimal))
print(type(is_active))

# latihan 3 string 
nama_depan = "ani"
nama_belakang = "sari"
nama_lengkap = f"{nama_depan} {nama_belakang}"
print("Nama Lengkap :", nama_lengkap)

# latihan 4 contra flow
angka = int(input("Masukkan Angka : "))

hasil = angka % 2
# if else
if hasil == 0:
    print("Angka ini Genap")
else:
    Print("Angka ini Ganjil")
    

    # latihan looping

    for i in range (1, 6):
        print(i)