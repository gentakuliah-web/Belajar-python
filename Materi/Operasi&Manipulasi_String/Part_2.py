# Operator dalam bentuk methods (Part 2)

# 1. Merubah case dari string
print("===== MERUBAH CASE =====")

# merubah semua ke upper case (huruf besar)
salam = "bro!"
print("normal = " + salam)
salam = salam.upper()
print("upper  = " + salam) # hasil: BRO!

# merubah semua ke lower case (huruf kecil)
alay = "aKu KeCe AbieezZz"
print("normal = " + alay)
alay = alay.lower()
print("lower  = " + alay)  # hasil: aku kece abieezzz


# 2. Pengecekan dengan isX method
# hasilnya selalu boolean (True/False), wajib pakai str() jika digabung dengan tanda +
print("\n===== PENGECEKAN (isX) =====")

# contoh pengecekan lower case & upper case
salam = "sist"
apakah_lower = salam.islower() # hasilnya bool
print(salam + " is lower = " + str(apakah_lower)) # hasil: True

apakah_upper = salam.isupper() # hasilnya bool
print(salam + " is upper = " + str(apakah_upper)) # hasil: False

# macam-macam method isX lainnya:
# .isalpha()   --> mengecek apakah semuanya huruf (dan tidak kosong)
# .isalnum()   --> mengecek apakah huruf dan angka (cocok untuk cek password)
# .isdecimal() --> mengecek apakah semuanya angka saja
# .isspace()   --> mengecek apakah berisi spasi, tab (\t), atau newline (\n)
# .istitle()   --> mengecek apakah semua kata dimulai dengan huruf besar

judul = "It Is Okay Not To Be Orkay"
cek_judul = judul.istitle() # hasil: True (jika ada apostrof seperti "It's" atau huruf depan kecil, jadi False)
print(judul + " is title = " + str(cek_judul))


# 3. Mengecek komponen dengan startswith() dan endswith()
# bersifat case-sensitive (huruf besar dan kecil harus persis sama)
# method bisa langsung ditempel ke string literal tanpa harus masuk variabel dulu
print("\n===== STARTSWITH & ENDSWITH =====")

cek_start = "Sangjangnim Oppa".startswith("Sangjangnim")
print("start = " + str(cek_start)) # hasil: True

cek_end = "Sangjangnim Oppak".endswith("Oppak")
print("end   = " + str(cek_end))   # hasil: True


# 4. Penggabungan komponen join() dan pemisahan split()
print("\n===== JOIN & SPLIT =====")

# list = kumpulan data di dalam kurung siku []
pisah = ['aku', 'sayang', 'kamu']
print("list awal :", pisah)

# .join() -> menggabungkan elemen list menjadi satu string dengan pemisah tertentu
gabungan = ','.join(pisah)
print("join koma  :", gabungan) # hasil: aku,sayang,kamu

gabungan = ' '.join(pisah)
print("join spasi :", gabungan) # hasil: aku sayang kamu

gabungan = ' ehm '.join(pisah)
print("join kata  :", gabungan) # hasil: aku ehm sayang ehm kamu

# .split() -> kebalikan dari join, memisahkan string kembali menjadi list
gabungan = "akuehmsayangehmkamu"
print("hasil split:", gabungan.split('ehm')) # hasil: ['aku', 'sayang', 'kamu']


# 5. Alokasi karakter: rjust(), ljust(), center()
# mengatur rata kanan, rata kiri, dan rata tengah berdasarkan total panjang karakter
print("\n===== ALOKASI KARAKTER =====")

kanan = "kanan".rjust(10)
print("'" + kanan + "'")  # hasil: '     kanan'

kiri = "kiri".ljust(10)
print("'" + kiri + "'")   # hasil: 'kiri      '

# .center() -> argumen ke-2 hanya boleh 1 karakter (jika kosong otomatis pakai spasi)
tengah = "tengah".center(20, ":") # argumen ke-2 untuk mengganti spasi dengan karakter lain
print("'" + tengah + "'") # hasil: ':::::::tengah:::::::'

# contoh tambahan .center() 1: membuat header/banner menggunakan simbol "="
header = " MENU UTAMA ".center(30, "=")
print("'" + header + "'")    # hasil: '========= MENU UTAMA ========='

# contoh tambahan .center() 2: tanpa argumen ke-2 (otomatis diisi spasi di kiri dan kanan)
sub_judul = "Python Dasar".center(20)
print("'" + sub_judul + "'") # hasil: '    Python Dasar    '

# kebalikannya -> .strip() untuk menghilangkan karakter/spasi di sisi kiri dan kanan
tengah = tengah.strip(":") # menghilangkan tanda ":"
print("'" + tengah + "'")  # hasil: 'tengah'

kanan = kanan.strip()      # tanpa argumen akan otomatis menghapus spasi
print("'" + kanan + "'")   # hasil: 'kanan'