'''
OPERASI LOGIKA / BOOLEAN
------------------------
NOT
- Membalik nilai
- True  -> False
- False -> True

OR
- True jika minimal
  satu bernilai True
- False hanya jika
  keduanya False

AND
- True jika keduanya
  bernilai True
- False jika ada yang
  False

XOR ^
- True jika nilai
  berbeda
- False jika nilai
  sama
'''
#application-nya
# NOT
print ("===NOT===")
a = True
b = False
c = not a 
d = not b
print("jika a benar tapi di NOT kan, maka a =", a,"menjadi",c)
print("jika b benar tapi di NOT kan, maka b =", b,"menjadi",d)

# OR (Jika salah satu true, maka hasilnya adalah true)
# ibarat tamnbah true>=1 & false=0
print ("===OR===")
a = True
b = False
c = a or b
print(a,'OR',b,'=',c)

a = False
b = True
c = a or b
print(a,'OR',b,'=',c)

a = True
b = True
c = a or b
print(a,'OR',b,'=',c)

a = False
b = False
c = a or b
print(a,'OR',b,'=',c)

# AND (jika dua buah nilai true, maka hasil true)
# ibarat kali true>=1 & false=0
print ("===AND===")
a = True
b = False
c = a and b
print(a,'AND',b,'=',c)

a = False
b = True
c = a and b
print(a,'AND',b,'=',c)

a = True
b = True
c = a and b
print(a,'AND',b,'=',c)

a = False
b = False
c = a and b
print(a,'AND',b,'=',c)

# XOR (hasil True jika kedua nilai berbeda)
print ("===XOR===")
a = True
b = False
c = a ^ b
print(a,'XOR',b,'=',c)

a = False
b = True
c = a ^ b
print(a,'XOR',b,'=',c)

a = True
b = True
c = a ^ b
print(a,'XOR',b,'=',c)

a = False
b = False
c = a ^ b
print(a,'XOR',b,'=',c)
