# Casting
# merubah tipe data menjadi tipe data lain
# tipe data = integer, float, string, boolean (0=False, selain 0=True)

x = 0 # integer 
y = 5.6 # float
z = True # boolean
Q = "0" # string, teks = error jika dikonversi ke integer atau float, karena bukan angka
        # string "" akan bernilai False, selain itu bernilai True
print ("nilai x adalah", x , "dengan tipe data", type(x))
print ("nilai y adalah", y , "dengan tipe data", type(y))
print ("nilai z adalah", z , "dengan tipe data", type(z))
print ("nilai Q adalah", Q , "dengan tipe data", type(Q))

print("-----------------------------------")
# Casting data
Data_float_1 = float(x) # merubah integer menjadi float
Data_string_1 = str(x) # merubah float menjadi string
Data_boolean_1 = bool(x) # merubah string menjadi boolean
#-----------------------------------
Data_integer_2 = int(y) # merubah float menjadi integer
Data_string_2 = str(y) # merubah float menjadi string
Data_boolean_2 = bool(y) # merubah string menjadi boolean
#-----------------------------------
Data_float_3 = float(z) # merubah integer menjadi float
Data_string_3 = str(z) # merubah float menjadi string
Data_integer_3 = int(z) # merubah string menjadi integer
#-----------------------------------
Data_integer_4 = int(Q) # merubah string menjadi integer
Data_float_4 = float(Q) # merubah string menjadi float
Data_boolean_4 = bool(Q) # merubah string menjadi boolean
#-----------------------------------
print("======CASTING INTEGER======")

print ("float x adalah", Data_float_1 , "dengan tipe data", type(Data_float_1))
print ("string x adalah", Data_string_1 , "dengan tipe data", type(Data_string_1)) #Sebatas teks bukan angka
print ("boolean x adalah", Data_boolean_1 , "dengan tipe data", type(Data_boolean_1))

print("======CASTING FLOAT======")

print ("float y adalah", Data_integer_2 , "dengan tipe data", type(Data_integer_2))
print ("string y adalah", Data_string_2 , "dengan tipe data", type(Data_string_2)) #Sebatas teks bukan angka
print ("boolean y adalah", Data_boolean_2 , "dengan tipe data", type(Data_boolean_2))

print("======CASTING BOOLEAN======")

print ("float z adalah", Data_float_3 , "dengan tipe data", type(Data_float_3))
print ("string z adalah", Data_string_3 , "dengan tipe data", type(Data_string_3)) #Sebatas teks
print ("integer z adalah", Data_integer_3 , "dengan tipe data", type(Data_integer_3))

print("======CASTING STRING======")

print ("integer Q adalah", Data_integer_4 , "dengan tipe data", type(Data_integer_4))
print ("float Q adalah", Data_float_4 , "dengan tipe data", type(Data_float_4))
print ("boolean Q adalah", Data_boolean_4 , "dengan tipe data", type(Data_boolean_4))
