
'''
#seleksi

angka = float(input("masukkan angka : "))

if angka % 2 == 0:
    print("angka genap")
else:
    print("angka ganjil")

# iteration
for i in range (1,11):
    print(i)
'''
    
# list data terstruktur di mulai dari index 0

list_siswa = [] # list kosong

# method untuk menambah data ke dalam list
# append()

#'''
list_siswa.append("farhan")
print("list_siswa")
list_siswa.append("herry")
list_siswa.append("aji")
print(list_siswa)


# insert() => spesifik index
list_siswa.insert(2,"aryo")
print(list_siswa)

list_siswa.append("farhan") #duplikat elemen
print(list_siswa)

#method untuk menghapus data dalam list

#remove()
list_siswa.remove("aryo") #case sensitif
print(list_siswa)

#pop
list_siswa.pop(0) #harus tahu posisi data
print(list_siswa)

#cara akses elemen di dalam list

#indexing =>index dari 0
print("data list siswa : ", list_siswa)
print("data pertama : ", list_siswa[0]) # data di ambil pada posisi awal

#list slicing (memotong list)
print(list_siswa[0:2])



#set{} =>himpunan

set_siswa ={'aji', 'herry', 'farhan'} # ini set kosong
print(set_siswa)

# method menambah data di dalam set{}
# add{}
set_siswa.add("budi")
print(set_siswa)

# method menghapus data di dalam set{}
#remove
set_siswa.remove("farhan")
print(set_siswa)

#discard
# => Jika elemen "budi" tidak ada dalam set_siswa, maka tidak terjadi apa-apa (set tidak berubah) dan
# tidak akan muncul error (kesalahan), yang menjadikannya lebih aman dibandingkan dengan metode remove().

set_siswa.discard("budi")
print(set_siswa)

# irisan (intersection), gabungan(join), Selisih

set_siswa_a = {"aji", "herry", "farhan"}
set_siswa_b = {"aji", "herry", "ario"}

# irisan(&) (intersection)
print("irisan", set_siswa_a & set_siswa_b)

# gabungan (|)
print("join : ", set_siswa_a | set_siswa_b)

#selisih (-)
print("selisih :", set_siswa_a - set_siswa_b)

# dictionary => kamus, key:value

kontak_telepon ={
    #key:value
    "aji":889,
    "farhan":887,
    "herry":886
}
print("kontak Telepon : ", kontak_telepon)

# indexing []
print("Kontak Telepon", kontak_telepon["farhan"]) # indexing akses dictionary

# nambah data
kontak_telepon["ario"] = 888
print("Kontak Telepon:", kontak_telepon)

# ubah value
kontak_telepon["roni"] = 998
print(kontak_telepon)

#hapus data

#pop()
del kontak_telepon["aji"]
print("kontak_telepon : ", kontak_telepon)

#keys() => kunci
print("kontek Telepon : ", kontak_telepon.keys())

#value => nilai
print("kontak_telepon : ", kontak_telepon.values())

# items () => key:value
print("Kontak_Telepon : ", kontak_telepon.items())

# nested dictionary => dict bersarang
karyawan = {
    "karyawan1":{
        "nama":"aryo",
        "ttl": 2000
    },
    "karyawan2":{
        "nama" : "farhan",
        "ttl" : 1991
  }
}
print("karyawan : ", karyawan['karyawan1']['nama']) #akses


















    