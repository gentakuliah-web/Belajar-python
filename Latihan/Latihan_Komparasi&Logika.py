# latsol
'''
1) Membuat gabungan area rentang dari angka

<--------(3)-------------(10)------->
[+++++++++][------------][+++++++]
maka buat kan sistem input yang menyatakan bilangan yang benar jika
memasukan angka kurang dari 3 atau lebih dari 10

2) Membuat irisan area rentang dari angka

<--------(3)-------------(10)------->
[---------][+++++++++++++][--------]
maka buat kan sistem input yang menyatakan bilangan yang benar jika
memasukan angka lebih dari 3 dan kurang dari 10
'''
#---------------- SOAL 1 ----------------
# buat soal di terminal
print("Membuat gabungan area rentang dari angka")
print("\n<--------(3)-------------(10)------->")
print("[++++++++][--------------][+++++++++]")
print("maka buat kan sistem input yang menyatakan bilangan yang benar jika")
print("memasukan angka kurang dari 3 atau lebih dari 10")
# buat tempat input
input_angka = float(input("\nMasukan jawban kamu disini ="))

# Sekenario <+++++(3)--------->
a = (input_angka <3)
print("mari lihat hasil kamu apakah benar kecil dari 3.")
print("maka pernyataan kamu:",a)

# Sekenario <--------(10)++++++>
b = (input_angka >10)
print("mari lihat hasil kamu apakah benar besar dari 10.")
print("maka pernyataan kamu:",b)

# kita gabungkan <+++++(3)---------(10)++++++>
c = a or b
print("mari lihat hasil kamu apakah benar kecil dari 3 atau besar dari 10")
print("maka pernyataan kamu:",c)

#---------------- SOAL 2 ----------------
# buat soal di terminal
print("Membuat irisan area rentang dari angka")
print("\n<--------(3)-------------(10)------->")
print("[--------][++++++++++++++][---------]")
print("maka buat kan sistem input yang menyatakan bilangan yang benar jika")
print("memasukan angka lebih dari 3 dan kurang dari 10")

# buat tempat input
input_angka = float(input("\nMasukan jawaban kamu disini = "))

# Skenario <---------(3)++++++>
a = (input_angka > 3)
print("mari lihat hasil kamu apakah benar besar dari 3.")
print("maka pernyataan kamu:", a)

# Skenario <+++++(10)--------->
b = (input_angka < 10)
print("mari lihat hasil kamu apakah benar kecil dari 10.")
print("maka pernyataan kamu:", b)

# kita gabungkan (irisan) <---------(3)+++++(10)--------->
c = a and b
print("mari lihat hasil kamu apakah benar besar dari 3 dan kurang dari 10")
print("maka pernyataan kamu:", c)