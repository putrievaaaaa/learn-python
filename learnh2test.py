#string
nama="aji"
print("nama saya adalah", nama)
teks ="aji suka belajar bahasa python programing"
# akses huruf tertentu menggunakan Index
print(teks[0]) # index awal

# string slicing
print(teks[0:8]) # start:stop(batas atas)
print(teks[4:]) #start - selesai

#string format
nama = farhan
hobi = mancing

print("halo nama saya", nama)
print("hobi saya", hobi)

#format f
print(f"halo nama saya", nama)

#input
nama = input("masukan nama kamu:")
usia = int(input("masukan usia kamu:"))
hobi = input("apa hobi kamu: ")

# \n => new line
print(f"data diri\nnama: {nama}\nusia:{usia}\nhobi:{hobi}")

#control flow
#aritmatika

a = 10
b = 5
print ( a + b)
Print(a - b)
print(a * b)
print(a / b)
print (a ** b) #operator pangkat
print(a % b) #operator modulus ( sisa hasil bagi)

#operator comparasion (perbandingan)

a = 10
b = 5
print (a != b) #true
print ( a == b ) #false
print ( a > b ) #true
print ( a < b ) #false
print ( a >= b ) #true
print ( a <= b )#true 

#logical operator (and, OR, not)
print( a > b and a >= b ) #true dan true hasilnya : true
print( a > b and a < b ) #true and false hasilnya: false karna salah satunya false
print( a > b or a < b ) # true atau false hasilnya : true karna salah 1 nya true

#IF ELSE

""""
if (kondisi => true):
    blok kode yang akan di esekusi
"""

nilai_siswa = 85

if nilai_siswa >= 90 #ini true
    print ("Grade A")
else:
    Print("kurang gacor") 
    #hasil : kurang gacor
     
  
#if elif else
nilai_siswa = int(input("masukan nilai kamu: "))

if nilai_siswa >= 90:
    Print("Grade A")
elif nilai_siswa > 90




#LOWER dan UPPER
teks = "saya ingin belajar bahasa Python"





