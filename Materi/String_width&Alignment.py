# Width and Multiline (Mengatur Lebar dan Baris pada String)

# Data awal
data_nama = "Ucup Surucup"
data_umur = 17
data_tinggi = 150.1
data_nomor_sepatu = 44


# 1. String Standard (satu baris)
print(f"{"DATA STRING".center(20,"=")}")
string_standar = f"nama = {data_nama}, umur = {data_umur}, tinggi = {data_tinggi}, sepatu = {data_nomor_sepatu}"
print(string_standar)


# 2. String Multiline menggunakan enter / newline (\n)
# \n digunakan untuk menurunkan teks ke baris baru
print("\n" + 5*"=" + " MULTILINE (NEWLINE) " + 5*"=")
string_newline = f"nama = {data_nama}, \numur = {data_umur}, \ntinggi = {data_tinggi}, \nsepatu = {data_nomor_sepatu}"
print(string_newline)


# 3. String Multiline menggunakan kutip triplets (""" ... """)
# tampilan di terminal akan mengikuti persis spasi dan enter yang kita ketik di dalam kutip 3
print("\n" + 5*"=" + " MULTILINE (TRIPLETS) " + 5*"=")
string_triplet = f"""nama = {data_nama}
umur = {data_umur}
tinggi = {data_tinggi}
sepatu = {data_nomor_sepatu}
"""
print(string_triplet)


# 4. Mengatur Lebar (Width) dan Rata Kanan (Alignment)
# format {:>N} -> tanda (>) artinya rata kanan, N adalah jumlah slot/lebar karakter
# jika panjang data kurang dari N, sisa slot di kiri otomatis diisi spasi
# jika panjang data lebih dari N, data tetap tampil utuh (tidak terpotong)
print("\n" + 5*"=" + " MENGATUR LEBAR " + 5*"=")
data_nama_pendek = "Ucup"

string_rata_kanan = f"""nama   = {data_nama_pendek:>5}
umur   = {data_umur:>5}
tinggi = {data_tinggi:>5}
sepatu = {data_nomor_sepatu:>5}
"""
print(string_rata_kanan)

# contoh perbandingan lebar 5 vs lebar 10
string_lebar_10 = f"""nama   = {data_nama_pendek:>5}
nama   = {data_nama_pendek:>10}
"""
print(string_lebar_10)