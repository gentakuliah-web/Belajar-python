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