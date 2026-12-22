#Operasi komparasi terdiri dari...
'''
Operasi komparasi:
    Lebih besar: >
    Lebih kecil: <
    Lebih besar atau sama dengan: >=
    Lebih kecil atau sama dengan: <=
    Sama dengan: ==
    Tidak sama dengan: !=
    Identitas objek: is
    Bukan objek yang sama: is not
'''
'''
komparasi untuk menyatakan apakah pernyataan itu benar atau tidak
Contoh perbandingan:
    a (variabel) < 1 (literal)
Catatan:
    Jangan gunakan is atau is not untuk membandingkan variabel
    dengan literal seperti angka atau teks. Gunakan == atau !=.
    Pengecualian umum: gunakan is atau is not saat membandingkan
    dengan None, misalnya nilai is None.
'''
# Perbandingan angka
a = 4
b = 2

# 1. Lebih besar dari (>)
print("========== lebih besar dari (>)")
hasil = a > 3
print(a, ">", 3, "=", hasil)
hasil = b > 3
print(b, ">", 3, "=", hasil)
hasil = b > 2
print(b, ">", 2, "=", hasil)

# 2. Kurang dari (<)
print("========== kurang dari (<)")
hasil = a < 3
print(a, "<", 3, "=", hasil)
hasil = b < 3
print(b, "<", 3, "=", hasil)
hasil = b < 2
print(b, "<", 2, "=", hasil)

# 3. Lebih dari sama dengan (>=)
print("========== lebih dari sama dengan (>=)")
hasil = a >= 3
print(a, ">=", 3, "=", hasil)
hasil = b >= 3
print(b, ">=", 3, "=", hasil)
hasil = b >= 2
print(b, ">=", 2, "=", hasil)

# 4. Kurang dari sama dengan (<=)
print("========== kurang dari sama dengan (<=)")
hasil = a <= 3
print(a, "<=", 3, "=", hasil)
hasil = b <= 3
print(b, "<=", 3, "=", hasil)
hasil = b <= 2
print(b, "<=", 2, "=", hasil)

# 5. Sama dengan (==)
print("========== sama dengan (==)")
hasil = a == 4
print(a, "==", 4, "=", hasil)
hasil = b == 4
print(b, "==", 4, "=", hasil)

# 6. Tidak sama dengan (!=)
print("========== tidak sama dengan (!=)")
hasil = a != 4
print(a, "!=", 4, "=", hasil)
hasil = b != 4
print(b, "!=", 4, "=", hasil)


# Membandingkan teks (string)
# Perbandingan string bersifat case-sensitive (membedakan huruf besar dan kecil)
# dan harus sama persis tiap hurufnya
print("========== membandingkan teks (string)")
kata = "Python"
print('kata == "Pthon":', kata == "Pthon")   # False (kurang huruf 'y')
print('kata != "piton":', kata != "piton")   # True (berbeda huruf & kapitalisasi)

# hal ini terjadi karena phython sudah membuat id setiap variabel. jika nilai suatu variabel sama dengan variabel lain
# maka id dari a dan b itu sama...
a = 5
b = 5
id_a = hex(id(a))
id_b = hex(id(b)) 
#-------------------
print("identitas a adalah",id_a)
print("identitas b adalah",id_b)
print("\noleh karena itu a is b itu",a is b)

# ------Bentuknya-------
# 7. 'is' sebagai komparasi object identity
# Digunakan untuk membandingkan memori/objek (variabel), bukan literal angka langsung
print("========== object identity (is)")
x = 5  # ini adalah assignment membuat object
y = 5
print("nilai x =", x, ", id =", hex(id(x)))
print("nilai y =", y, ", id =", hex(id(y)))
hasil = x is y
print("x is y =", hasil)

x = 5
y = 6
print("nilai x =", x, ", id =", hex(id(x)))
print("nilai y =", y, ", id =", hex(id(y)))
hasil = x is y
print("x is y =", hasil)

# 8. 'is not' sebagai komparasi object identity
print("========== object identity (is not)")
x = 5
y = 5
print("nilai x =", x, ", id =", hex(id(x)))
print("nilai y =", y, ", id =", hex(id(y)))
hasil = x is not y
print("x is not y =", hasil)

x = 5
y = 6
print("nilai x =", x, ", id =", hex(id(x)))
print("nilai y =", y, ", id =", hex(id(y)))
hasil = x is not y
print("x is not y =", hasil)