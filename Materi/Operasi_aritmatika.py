# Variabel
a = 10
b = 3
# Operasi Aritmatika
#--------------------------------
# Penjumlahan
c = a + b
print("Hasil penjumlahan", a, "+", b, "=", c)

# pengurangan
c = a - b
print("Hasil pengurangan", a, "-", b, "=", c)

# perkalian
c = a * b
print("Hasil perkalian", a, "*", b, "=", c)

# pembagian
c = a / b
print("Hasil pembagian", a, "/", b, "=", c)

#Exponentiation (pangkat)
c = a ** b
print("Hasil pangkat", a, "**", b, "=", c)

# modulus (sisa bagi)
c = a % b
print("Hasil modulus", a, "%", b, "=", c)

# floor division (pembagian bulat) / hasil bagi yang dibulatkan ke bawah
c = a // b
print("Hasil floor division", a, "//", b, "=", c)
#--------------------------------

#prioritas operasi aritmatika
''' # Hirarki operasi aritmatika
Hirarki:
    Kurung dulu: ()
    Eksponen: **
    Perkalian, pembagian, pembagian bulat, dan sisa: * / // %
    Penjumlahan dan pengurangan: + -
'''
# Latihan   
a = 5
b = 2
c = (a + b)/(2*a-(b+1)) * (b**2) + 1
int_c= int(c)
print("hasil operasi aritmatika dengan prioritas adalah", int_c)