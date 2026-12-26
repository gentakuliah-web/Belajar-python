# ==========================================================
# Latihan Percabangan: Kalkulator Sederhana
# ==========================================================
# Alur Program:
# 1. Ambil data dari user (angka_1, operator, angka_2)
# 2. Cek operator menggunakan percabangan (if - elif - else)
# 3. Hitung dan tampilkan hasilnya dengan f-string

print(20*"=")
print("Kalkulator Sederhana")
print(20*"=" + "\n")

# 1. Mengambil input dari user
# Pakai float() bukan int() supaya user bisa memasukkan angka desimal (koma)
angka_1  = float(input("masukan angka 1 = "))
operator = input("operator (+,-,x,/) : ")
angka_2  = float(input("masukan angka 2 = "))

# 2. Percabangan sesuai operator yang dipilih
if operator == "+":
    hasil = angka_1 + angka_2
    print(f"hasilnya adalah {hasil}")

elif operator == "-":
    hasil = angka_1 - angka_2
    print(f"hasilnya adalah {hasil}")

# Pakai operator logika "or" agar user bisa mengetik "x" ATAU "*" untuk perkalian
# Catatan: jangan pakai "and", karena 1 input tidak mungkin bernilai "x" dan "*" sekaligus
elif operator == "x" or operator == "*":
    hasil = angka_1 * angka_2
    print(f"hasilnya adalah {hasil}")

elif operator == "/":
    hasil = angka_1 / angka_2
    print(f"hasilnya adalah {hasil}")

# 3. Menangani kesalahan jika user memasukkan operator selain (+, -, x, *, /)
else:
    print("masukan yang bener dong!, aku pusying")

print("Akhir dari program, terima gajih!")