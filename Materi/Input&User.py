# input
Nama_Hewan = input("Masukkan nama hewan: ") # input yang dimasukan selalu bertipe data string
print("Nama Hewan kamu sekarang adalah:", Nama_Hewan,";dengan tipe data", type(Nama_Hewan))

# Cara mengubah tipe data inputan
Data_Tb = input("Masukkan tinggi badan kamu: ") # input yang dimasukan selalu bertipe data string
Tb = float(Data_Tb) # Pakai operator casting untuk mengubah tipe data 
print("Tinggi badan kamu sekarang adalah:", Tb,";dengan tipe data", type(Tb))

# Data Boolean
Argumen_1 = bool(int(input("menurut kamu, apakah bumi itu bulat? (True/False): "))) 
# input yang dimasukan selalu bertipe data string
print("jawaban kamu:", Argumen_1,";dengan tipe data", type(Argumen_1))