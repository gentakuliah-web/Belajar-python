# Format String (f-string)
# memudahkan pembuatan data tipe string dengan tipe data lain tanpa perlu casting str()

# 1. Contoh Generic (String, Boolean, Angka)
print("===== GENERIC =====")

# string
nama = "ucup"
format_nama = f"hello {nama}"
print(format_nama) # hasil: hello ucup

# boolean
status_bool = False
format_bool = f"boolean = {status_bool}"
print(format_bool) # hasil: boolean = False

# angka biasa
angka_1 = 2005.5
format_angka_1 = f"angka = {angka_1}"
print(format_angka_1) # hasil: angka = 2005.5


# 2. Bilangan Bulat (:d)
# hanya untuk tipe data integer (akan error jika angkanya float/desimal)
print("\n===== BILANGAN BULAT =====")
angka_bulat = 15
format_bulat = f"bilangan bulat = {angka_bulat:d}"
print(format_bulat) # hasil: bilangan bulat = 15


# 3. Bilangan dengan Ordo Ribuan (:,)
# otomatis menambahkan pemisah koma setiap 3 digit
print("\n===== ORDO RIBUAN =====")
angka_jutaan = 2000000
format_jutaan = f"jutaan = {angka_jutaan:,}"
print(format_jutaan) # hasil: jutaan = 2,000,000


# 4. Bilangan Desimal (:.Nf)
# mengatur jumlah angka di belakang titik desimal (f = float)
print("\n===== BILANGAN DESIMAL =====")
angka_desimal = 2005.54321
format_desimal_2 = f"desimal (2 angka) = {angka_desimal:.2f}"
print(format_desimal_2) # hasil: desimal (2 angka) = 2005.54

format_desimal_3 = f"desimal (3 angka) = {angka_desimal:.3f}"
print(format_desimal_3) # hasil: desimal (3 angka) = 2005.543


# 5. Menampilkan Leading Zero (:0total.Nf)
# total karakter dihitung dari depan sampai belakang (termasuk titik desimal)
# angka 0 di depan total akan mengisi ruang kosong dengan angka 0 (jika tanpa 0, diisi spasi)
print("\n===== LEADING ZERO =====")
angka_leading = 2005.54321
format_spasi = f"tanpa 0 = {angka_leading:10.3f}"  # total 10 karakter -> '  2005.543'
print(format_spasi)

format_nol = f"pakai 0 = {angka_leading:010.3f}"   # total 10 karakter -> '002005.543'
print(format_nol)


# 6. Menampilkan Tanda + atau - (:+d / :+.Nf)
# tanda minus (-) otomatis muncul, tambahkan (+) agar tanda plus juga ikut tampil
print("\n===== TANDA PLUS & MINUS =====")
angka_minus = -10
angka_plus = +10.1234

format_minus = f"minus = {angka_minus:+d}"
format_plus  = f"plus  = {angka_plus:+.2f}"

print(format_minus) # hasil: minus = -10
print(format_plus)  # hasil: plus  = +10.12


# 7. Memformat Persen (:.N%)
# otomatis mengalikan 100 dan menambahkan simbol %
print("\n===== PERSEN =====")
persentase = 0.045
format_persen = f"persen = {persentase:.2%}"
print(format_persen) # hasil: persen = 4.50%


# 8. Melakukan Operasi Aritmatika di Dalam Placeholder {}
print("\n===== OPERASI ARITMATIKA =====")
harga = 10000
jumlah = 5
format_total = f"harga total = Rp. {harga*jumlah:,}"
print(format_total) # hasil: harga total = Rp. 50,000


# 9. Format Angka Lain (Binary, Octal, Hexadecimal)
print("\n===== FORMAT ANGKA LAIN =====")
angka_basis = 255
format_binary = f"binary = {bin(angka_basis)}" # basis 2 (0b...)
format_octal  = f"octal  = {oct(angka_basis)}" # basis 8 (0o...)
format_hex    = f"hex    = {hex(angka_basis)}" # basis 16 (0x...)

print(format_binary) # hasil: binary = 0b11111111
print(format_octal)  # hasil: octal  = 0o377
print(format_hex)    # hasil: hex    = 0xff