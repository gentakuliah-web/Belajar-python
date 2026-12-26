# ==========================================================
# IF dan ELSE Statement (Control Flow / Percabangan)
# ==========================================================
# Sebelumnya, program kita hanya berjalan satu alur (linear):
#   Input -> Program -> Stop
#
# Dengan IF & ELSE, kita bisa mengatur alur program (percabangan):
#   Input -> [Kondisi (True/False)]
#               ├── Jika True  -> Jalankan Aksi IF   -> Program Selanjutnya
#               └── Jika False -> Jalankan Aksi ELSE -> Program Selanjutnya
#
# 3 Komponen Utama IF Statement:
# 1. if nya
# 2. kondisinya (wajib menghasilkan tipe data boolean: True / False)
# 3. aksinya (kode yang dijalankan jika kondisi True)

nama = input("Siapa nama anda? ")


# ----------------------------------------------------------
# 1. Program IF Inline (Satu Baris)
# ----------------------------------------------------------
# Cocok dipakai HANYA jika aksinya cuma 1 baris singkat.
# Format: if <kondisi>: <aksi>

print("\n===== 1. IF INLINE =====")
if nama == "ucup": print("Kamu Ganteng abieeez!!!!")
print(f"Terima kasih {nama}") # ini program selanjutnya (selalu dieksekusi)


# ----------------------------------------------------------
# 2. Program IF dengan Indentation (Menjorok ke Dalam)
# ----------------------------------------------------------
# Di Python, blok kode tidak pakai kurung kurawal {}, melainkan pakai INDENTASI (Tab / 4 spasi).
# Semua baris yang menjorok ke dalam akan dianggap milik IF (hanya jalan jika kondisi True).
# Untuk keluar dari blok IF, cukup hapus indentasi (rata kiri lagi).

print("\n===== 2. IF INDENTATION =====")
if nama == "ucup":
    print("Kamu ganteng abieeeez!")   # aksi 1 (di dalam IF)
    print("Kamu juga keren banget!")  # aksi 2 (di dalam IF)
print(f"Terima kasih {nama}")         # di luar IF (selalu dieksekusi mau True atau False)


# ----------------------------------------------------------
# 3. ELSE Statement (Aksi Alternatif jika Kondisi False)
# ----------------------------------------------------------
# Jika hanya pakai IF, saat kondisi False program langsung lewat tanpa aksi.
# Dengan ELSE, kita bisa menentukan aksi khusus saat kondisi bernilai False.
# Catatan: posisi "else:" wajib rata kiri sejajar dengan "if", lalu diakhiri titik dua (:)

print("\n===== 3. ELSE STATEMENT =====")
if nama == "otong":
    print("Hai otooong, si keren!!!")       # dijalankan jika kondisi True
else:
    print("Ah kamu bukan otong, kamu gak keren! :(") # dijalankan jika kondisi False

print("akhir dari program")                 # di luar IF-ELSE (selalu dieksekusi)