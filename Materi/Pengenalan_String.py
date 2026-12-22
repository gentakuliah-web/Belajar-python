'''
CATATAN STRING PYTHON (VERSI RINGKAS)
--------------------------------------
String = kumpulan karakter (huruf, angka, spasi, simbol) bertipe `str`.

1. Kutip Tunggal vs Ganda
   - '...' dan "..." sama fungsinya.
   - Gabungkan biar nggak bentrok: 'Judul: "Analisis Balok"' atau "Catatan 'Jumat'".

2. Escape Character (\)
   - \'  : kutip satu di dalam string
   - \\  : backslash literal (berguna buat path / regex)
   - \t  : tab
   - \b  : backspace (menghapus karakter sebelumnya)
   - \n  : baris baru (LF - umum di Linux/macOS)
   - \r\n: CRLF (konvensi baris baru di Windows)

3. Raw String (r"...")
   - Mengabaikan bentuk segala escape character.
     (contoh: r"D:\project\web belajar daoa").

4. Multi-line String (kutip tiga: tanda kutip tunggal atau ganda)
   - Mempertahankan enter/spasi persis seperti yang diketik (bisa dikombinasi
     dengan `r` menjadi r"""...""").
'''

# 1. Kutip tunggal & ganda
teks_satu = 'Halo, ini kutip satu'  # teks pakai kutip satu
teks_dua = "Halo, ini kutip dua"    # teks pakai kutip dua (hasilnya sama)
gabung_kutip = 'Judul: "Analisis Balok"'  # kutip dua di dalam aman karena luarnya kutip satu
print(teks_satu)     
print(teks_dua)      
print(gabung_kutip)  

# 2. Escape character (\)
print("Kutipan: Jum\'at")            # \' agar kutip satu tidak menutup string
print("Backslash: C:\\folder\\data.txt")  # \\ agar tanda \ muncul di hasil
print("Tab:\tKolom 1\tKolom 2")        # \t memberi jarak tab
print("Backspace: ABC\bD")            # \b menghapus huruf sebelumnya
print("Newline LF: Baris 1\nBaris 2")  # \n pindah ke baris baru (LF) untuk macos/linux
print("CRLF: Baris 1\r\nBaris 2")      # \r\n pindah baris gaya CRLF untuk windows 
# CR tidak saya tulis karena itu untuk unit OS lama

# 3. Raw string (r"...") -> huruf \ diperlakukan apa adanya
path_raw = r"D:\project\web belajar daoa"  # command r = tidak menjadikan kode escape sebagai command
print("Path raw:", path_raw)               

# 4. Multi-line string ("""...""" & r"""...""")
catatan = """Baris pertama
Baris kedua
Baris ketiga"""  # spasi dan enter ikut ditulis diterminal
print(catatan)   

catatan_raw = r"""Path: D:\project\web belajar daoa
Status: aman"""  # gabung raw dan multi-baris
print(catatan_raw)  