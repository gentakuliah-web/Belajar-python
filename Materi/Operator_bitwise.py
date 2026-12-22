'''
OPERASI BITWISE, REPRESENTASI BINER & KENAPA ADA PANGKAT / PENJUMLAHAN
----------------------------------------------------------------------
Bitwise = operasi logika yang dijalankan langsung pada masing-masing bit
          dari representasi biner integer.

Cara melihat biner di Python:
- Gunakan format(variabel, '08b') untuk menampilkan angka dalam biner 8-bit
  (contoh: format(2, '08b') -> '00000010').

Kenapa ada pangkat 0, pangkat 1, dan dijumlahkan?
- Sistem biner memakai basis 2, dihitung dari kanan (index 0) ke kiri.
- Pangkat 0 (2^0 = 1) adalah posisi satuan; pangkat 1 (2^1 = 2) di kirinya.
- Nilai desimal = jumlah bobot (2^n) pada posisi bit yang bernilai 1.

Peta bit (8-bit):
Index  : 7 6 5 4 3 2 1 0
Pangkat: 2^7 2^6 2^5 2^4 2^3 2^2 2^1 2^0
Nilai  : 128 64 32 16  8  4  2  1

Representasi biner dari gambar:
Index  : 7 6 5 4 3 2 1 0
int 2  : 0 0 0 0 0 0 1 0  -> 2^1 = 2
int 1  : 0 0 0 0 0 0 0 1  -> 2^0 = 1
int 9  : 0 0 0 0 1 0 0 1  -> 2^3 + 2^0 = 8 + 1 = 9

Operator bitwise:
- |  : OR  (bitwise OR)
- &  : AND (bitwise AND)
- ^  : XOR (bitwise XOR)
- ~  : NOT (bitwise NOT)

Contoh operasi (2 | 1):
Index  : 7 6 5 4 3 2 1 0
2      : 0 0 0 0 0 0 1 0
1      : 0 0 0 0 0 0 0 1  |
--------------------------
Hasil  : 0 0 0 0 0 0 1 1  -> 2^1 + 2^0 = 2 + 1 = 3

Penjelasan NOT (~), Flip Bit, dan Shifting (Pergeseran Bit):
- NOT (~): di Python integer bertanda (signed), ~a tidak sekadar membalik 0/1
  secara visual, tapi mengikuti rumus two's complement: ~a = -(a + 1)
  (contoh: ~9 = -10, karena polanya bercermin ke sisi negatif).
- Flip bit (XOR ^ dengan mask): kalau mau membalik bit (0 jadi 1, 1 jadi 0)
  tanpa efek minus ala ~, gunakan XOR dengan mask berisi 1 (misal 0b11111111
  untuk 8-bit).
- Shift Right (>>): menggeser bit ke kanan sebanyak n langkah; bit paling kanan
  terbuang dan sisi kiri diisi bit tanda/0 (efeknya mirip pembagian bulat 2^n).
- Shift Left (<<): menggeser bit ke kiri sebanyak n langkah; bit paling kiri
  keluar dan sisi kanan diisi 0 (efeknya mirip perkalian dengan 2^n).
'''
# Episode 13 - Operator Bitwise (Kelas Terbuka)
# Referensi: http://www.youtube.com/watch?v=-VrqfCGwr88

a = 9
b = 5

# 1. Bitwise OR (|) ibarat proses tambah antar binernya 
c = a | b
print("\n========== OR ==========")
print("nilai :", a, ", binary :", format(a, "08b"))
print("nilai :", b, ", binary :", format(b, "08b"))
print("-------------------------- (|)")
print("nilai :", c, ", binary :", format(c, "08b"))

# 2. Bitwise AND (&) ibarat proses perkalian antar binernya
c = a & b
print("\n========== AND ==========")
print("nilai :", a, ", binary :", format(a, "08b"))
print("nilai :", b, ", binary :", format(b, "08b"))
print("-------------------------- (&)")
print("nilai :", c, ", binary :", format(c, "08b"))

# 3. Bitwise XOR (^)
c = a ^ b
print("\n========== XOR ==========")
print("nilai :", a, ", binary :", format(a, "08b"))
print("nilai :", b, ", binary :", format(b, "08b"))
print("-------------------------- (^)")
print("nilai :", c, ", binary :", format(c, "08b"))

# 4. Bitwise NOT (~)
# Integer Python bertanda (signed), jadi ~a menghasilkan -(a + 1)
c = ~a
print("\n========== NOT ==========")
print("nilai :", a, ", binary :", format(a, "08b"))
print("-------------------------- (~)")
print("nilai :", c, ", binary :", format(c, "08b"))

# Trik flip bit 8-bit pakai XOR dengan mask 0b11111111
d = 0b0000001001110110
e = 0b1111111111111111
print("nilai :", e ^ d, ", binary :", format(e ^ d, "08b"))

# 5. Shift Right (>>) - geser bit ke kanan (efeknya mirip bagi 2^n)
c = a >> 2
print("\n========== >> ==========")
print("nilai :", a, ", binary :", format(a, "08b"))
print("-------------------------- (>>)")
print("nilai :", c, ", binary :", format(c, "08b"))

# 6. Shift Left (<<) - geser bit ke kiri (efeknya mirip kali 2^n)
c = a << 2
print("\n========== << ==========")
print("nilai :", a, ", binary :", format(a, "08b"))
print("-------------------------- (<<)")
print("nilai :", c, ", binary :", format(c, "08b"))