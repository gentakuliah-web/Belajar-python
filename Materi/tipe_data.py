# mengenal tipe data
# Data ada dua yaitu integer dan float
x = 2 # integer tanpa koma
y = 5.6 # float dengan koma

print ("nilai x adalah", x)
print ("dengan tipe data", type(x))
print ("Dan")
print ("nilai y adalah", y)
print ("dengan tipe data", type(y))

# tipe data string adalah tipe data yang berisi teks
nama = "genta" # string
print ("didata ini terdapat nama", nama)
print ("dengan tipe data", type(nama))

# tipe data boolean adalah tipe data yang berisi nilai 
# benar atau salah
x = True # boolean
y = False # boolean
print ("jika x bernilai", x)
print ("dengan tipe data", type(x))
print ("dan jika y bernilai", y)
print ("dengan tipe data", type(y))

## tipe data khusus
# bilangan kompleks 
bil_kompleks = complex(2, 3) # (bil real, bil imajiner)
print ("bilangan kompleks soal nomor 1 adalah", bil_kompleks)
print ("dengan tipe data", type(bil_kompleks))

# tipe data dari bahasa C
from ctypes import c_double
data_c_double = c_double(10.5) # tipe data double
print ("nilai dari data c_double adalah", data_c_double.value)
print ("dengan tipe data", type(data_c_double))