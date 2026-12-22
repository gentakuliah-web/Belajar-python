'''
OPERATOR ASSIGNMENT (PENUGASAN SINGKAT)
---------------------------------------
Assignment = cara menyederhanakan persamaan bilangan yang dioperasikan
             dengan dirinya sendiri dan suatu angka (literal) / nilai lain.

Bentuk umum:
- a = a + 1   ->  a += 1 
- a = a - 2   ->  a -= 2
- a = a * 5   ->  a *= 5 
- a = a / 2   ->  a /= 2
- a = a % 3   ->  a %= 3 (modulus)
- a = a // 3  ->  a //= 3 (floor)
- a = a ** 3  ->  a **= 3 (eksponen)

Bisa juga untuk bitwise / boolean:
- |=  : OR
- &=  : AND
- ^=  : XOR
- >>= : shift right # note ubah dulu dalam bentuk format 0b agar tau bentuk binernya
- <<= : shift left  # note ubah dulu dalam bentuk format 0b agar tau bentuk binernya
'''

# Episode 14 - Operator Assignment (Kelas Terbuka)
# Referensi: http://www.youtube.com/watch?v=49KDyhzgCmA

# 1. Operasi matematika + assignment
a = 5  # ini adalah assignment
print("nilai a =", a)

print ('\n------- operasional dengan (=) --------')
a += 1  # artinya adalah a = a + 1
print("nilai a += 1, nilai a menjadi", a)

a -= 2  # artinya adalah a = a - 2
print("nilai a -= 2, nilai a menjadi", a)

a *= 5  # artinya adalah a = a * 5
print("nilai a *= 5, nilai a menjadi", a)

a /= 2  # artinya adalah a = a / 2
print("nilai a /= 2, nilai a menjadi", a)

b = 10
print("\nnilai b =", b)

b %= 3  # artinya adalah b = b % 3
print("nilai b %= 3, nilai b menjadi", b)

b = 10
print("\nnilai b =", b)

b //= 3  # artinya adalah b = b // 3
print("nilai b //= 3, nilai b menjadi", b)

a = 5
print("\nnilai a =", a)

a **= 3  # artinya adalah a = a ** 3
print("nilai a **= 3, nilai a menjadi", a)

# 2. Operasi bitwise + assignment
print ('\n------- bitwise dengan (=) --------')
c = True
print("\nnilai c =", c)
c |= False
print("nilai c |= False, nilai c menjadi", c)

c = False
print("nilai c =", c)
c |= False
print("nilai c |= False, nilai c menjadi", c)

c = True
print("\nnilai c =", c)
c &= False
print("nilai c &= False, nilai c menjadi", c)

c = True
print("nilai c =", c)
c &= True
print("nilai c &= True, nilai c menjadi", c)

c = True
print("nilai c =", c)
c ^= False
print("nilai c ^= False, nilai c menjadi", c)

c = True
print("nilai c =", c)
c ^= True
print("nilai c ^= True, nilai c menjadi", c)

print ('\n------- Shifting dengan (=) --------')
# 3. Shifting + assignment
d = 0b0100 # menyatakan angka 4 dalam bentuk biner dgn diawali command 0b
print("\nnilai d =", format(d, "04b")) # penggunan 0..b (04b) "binner yang di load berapa banyak"

d >>= 2
print("nilai d >>= 2, nilai d menjadi", format(d, "04b"))

d <<= 1
print("nilai d <<= 1, nilai d menjadi", format(d, "04b"))