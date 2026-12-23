# 1. menyambung string (concatenate)
''' kita mau bikin kata kata yang saling dihunbungka'''
Nama_1 = "Ucup"
kata_penghubung = " dan" # ada space distring-nya
Nama_2 = " Dapoy" # ada space distring-nya

Kalimat = Nama_1 + kata_penghubung + Nama_2
# atau kita bisa menggunakan space "{kutip kosong}"
Kalimat_2 = Nama_1 + "  " + kata_penghubung + Nama_2
print (Kalimat)
print (Kalimat_2)

# 2. Menghitung panjang string
panjang = len(Kalimat) # menghitung panjang string (huruf & Space juga)
print("panjang satuan",Kalimat,"adalah =",panjang)
# atau
print("panjang dari" + Kalimat + "=" + str(panjang)) # str berfungsi sebagai casting dari panjang (int-> string)
# dalam kasus ini kita menggabungkan string dengan string (varibel) juga bisa

# 3. operator untuk string
# mengecek apakah ada komponen char atau string di string
print ("\n===== IN =====")
# COMMAND IN
U = "Uc"
status = U in Kalimat # menyatakan true/false (boolean)
print(U + " " + "ada di kalimat"+ " " + Kalimat + " " + "dengan status:" + str(status)) # str untuk status(boolean->str)
# command untuk mengetahui apakah U (str) berada pada kalimat (str) juga

U = "kont"
status = U in Kalimat # menyatakan true/false (boolean)
print(U + " " + "ada di kalimat"+ " " + Kalimat + " " + "dengan status:" + str(status)) # str untuk status(boolean->str)
# command untuk mengetahui apakah U (str) berada pada kalimat (str) juga

print ("===== NOT IN =====")
# COMMAND NOT IN
U = "Uc"
status = U not in Kalimat # menyatakan true/false (boolean)
print(U + " " + "tidak ada di kalimat"+ " " + Kalimat + " " + "dengan status:" + str(status)) # str untuk status(boolean->str)
# command untuk mengetahui apakah U (str) tidak berada pada kalimat (str) juga

U = "kont"
status = U not in Kalimat # menyatakan true/false (boolean)
print(U + " " + "tidak ada di kalimat"+ " " + Kalimat + " " + "dengan status:" + str(status)) # str untuk status(boolean->str)
# command untuk mengetahui apakah U (str) tidak berada pada kalimat (str) juga

# mengulang string
print ("wk"*10) # pengulangan string dengan *10 di depan 
print (15*"wk") # pengulangan string dengan 15* di belakang juga bisa 

# indexing
# mengambil data/karakter tertentu dari string menggunakan kurung siku []
# catatan: posisi index selalu dimulai dari 0 (bukan 1)
# "Ucup dan Dapoy" -> U(0), c(1), u(2), p(3), ' '(4), d(5), a(6), n(7), ' '(8), D(9), a(10), p(11), o(12), y(13)

print("\n===== INDEXING =====")
print("index ke-0 : " + Kalimat[0])    # mengambil huruf pertama -> U
print("index ke-1 : " + Kalimat[1])    # mengambil huruf kedua -> c
print("index ke-6 : " + Kalimat[6])    # mengambil karakter acak ke-6 -> a

# indexing negatif (mengambil dari belakang)
# tidak ada -0 karena sama saja dengan 0, jadi langsung mulai dari -1
print("index ke-(-1) : " + Kalimat[-1]) # mengambil karakter paling akhir -> y
print("index ke-(-2) : " + Kalimat[-2]) # mengambil karakter kedua dari belakang -> o

# indexing dengan range / rentang [awal:akhir]
# tanda titik dua (:) artinya "sampai"
# PENTING: index terakhir di Python tidak ikut diambil, jadi harus ditambah 1
print("index ke-[0:3] : " + Kalimat[0:4])   # ambil index 0 sampai 3 -> "Ucup" (tulis 4 di belakang)
print("index ke-[5:7] : " + Kalimat[5:8])   # ambil index 5 sampai 7 -> "dan" (tulis 8 di belakang)
print("index ke-[9:13] : " + Kalimat[9:14]) # ambil index 9 sampai 13 -> "Dapoy" (tulis 14 di belakang)

# indexing dengan jeda / loncatan (increment) [awal:akhir:jeda]
print("index ke-[0,2,4,6,8,10,12] : " + Kalimat[0:14:2]) # ambil dari index 0 sampai 13 dengan loncat 2 -> "Uu a ao"

# item paling kecil (min) dan paling besar (max)
# urutan kecil/besarnya ditentukan berdasarkan nilai ASCII code tiap karakter
print("\n===== MIN & MAX =====")
print("paling kecil : " + min(Kalimat)) # hasilnya spasi ' ' (ASCII 32)
print("paling besar : " + max(Kalimat)) # hasilnya huruf 'y' (ASCII 121, paling besar di "Ucup dan Dapoy")

# ASCII code
# setiap karakter (huruf, angka, simbol, spasi) punya kode angka standar (ASCII)
print("\n===== ASCII CODE =====")

# 1. ord() -> mengubah 1 karakter (str) menjadi kode angka ASCII (int)
ascii_code = ord(" ")
print("ASCII code untuk spasi adalah " + str(ascii_code)) # hasil: 32

huruf_1 = "u" # wajib pakai kutip karena string
ascii_u = ord(huruf_1)
print("ASCII code untuk '" + huruf_1 + "' adalah " + str(ascii_u)) # hasil: 117

# 2. chr() -> kebalikannya, mengubah kode angka ASCII (int) menjadi karakter (str)
angka_chr1 = 117
ascii_117 = chr(angka_chr1)
print("karakter untuk ASCII " + str(angka_chr1) + " adalah " + ascii_117) # hasil: u

# 4. Operator dalam bentuk method
# method adalah fungsi yang menempel langsung pada objek/string menggunakan tanda titik (.)
# beda dengan fungsi biasa seperti len(Kalimat) yang berdiri sendiri

print("\n===== OPERATOR METHOD =====")
Kalimat_3 = "kalo suka kamu kenapa gak ditembak aja?"

# .count() -> menghitung jumlah kemunculan karakter/kata tertentu di dalam string (hasilnya int)
jumlah_a = Kalimat_3.count("a") #int
print("banyak huruf 'a' di kalimat " + '"' + Kalimat_3 + '"' + " berjumlah " + str(jumlah_a)) # hasil: 9