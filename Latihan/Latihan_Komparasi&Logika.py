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

3) Membuat gabungan dua area rentang dari angka

<-----(0)+++++(5)------------(8)+++++(11)----->
[-----][+++++][--------------][+++++][-------]
maka buat kan sistem input yang menyatakan bilangan yang benar jika
memasukan angka lebih dari 0 dan kurang dari 5,
atau lebih dari 8 dan kurang dari 11

4) Membuat gabungan dua area rentang dari angka

<+++++(0)---------(5)+++++++(8)---------(11)+++++>
[+++++][---------][+++++++++][---------][+++++]
maka buat kan sistem input yang menyatakan bilangan yang benar jika
memasukan angka kurang dari 0,
atau antara 5 dan 8 (lebih dari 5 dan kurang dari 8),
atau lebih dari 11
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

#---------------- SOAL 3 ----------------
print("Membuat gabungan dua area rentang dari angka")
print("\n<-----(0)+++++(5)------------(8)+++++(11)----->")
print("[-----][+++++][--------------][+++++][-------]")
print("maka buat kan sistem input yang menyatakan bilangan yang benar jika")
print("memasukan angka lebih dari 0 dan kurang dari 5,")
print("atau lebih dari 8 dan kurang dari 11")

# buat tempat input
input_angka = float(input("\nMasukan jawaban kamu disini = "))

#sekenario gabungan
a = 0 < input_angka < 5 or 8 < input_angka < 11
print("maka pernyataan kamu:",a)

#---------------- SOAL 3 ----------------
print("Membuat gabungan dua area rentang dari angka")
print("\n<+++++(0)---------(5)+++++++(8)---------(11)+++++>")
print("[+++++][---------][+++++++++][---------][+++++]")
print("maka buat kan sistem input yang menyatakan bilangan yang benar jika")
print("memasukan angka kurang dari 0,")
print("atau lebih dari 5 dan kurang dari 8,")
print("atau lebih dari 11")

# buat tempat input
input_angka = float(input("\nMasukan jawaban kamu disini = "))

#sekenario gabungan
a = input_angka < 0 or 5 < input_angka < 8 or input_angka > 11
print("maka pernyataan kamu:",a)