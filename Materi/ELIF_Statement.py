# ==========================================================
# ELIF (Else If) Statement
# ==========================================================
# Perbedaan IF-ELSE biasa dengan IF-ELIF-ELSE:
# - IF-ELSE      : hanya bisa mengecek 1 kondisi (True atau False).
# - IF-ELIF-ELSE : bisa mengecek BANYAK kondisi secara berurutan.
#
# Alur Program (Flowchart) ELIF:
#   Input -> [Kondisi 1]
#               ├── True  -> Aksi True 1  -> Akhir Program
#               └── False -> [Kondisi 2 (elif)]
#                               ├── True  -> Aksi True 2  -> Akhir Program
#                               └── False -> [Kondisi 3 (elif)]
#                                               ├── True  -> Aksi True 3 -> Akhir Program
#                                               └── False -> Aksi False (else) -> Akhir Program
#
# Struktur Sintaks:
# if kondisi_1:
#     aksi_true_1
# elif kondisi_2:
#     aksi_true_2
# elif kondisi_3:      # <-- elif bisa ditambah sebanyak yang kita mau
#     aksi_true_3
# else:
#     aksi_false       # <-- jalan hanya jika SEMUA kondisi di atas bernilai False

nama = input("Nama kamu siapa? ")

if nama == "ucup":                   # kondisi 1
    print("Hai ganteng banget!")     # aksi true 1
elif nama == "otong":                # kondisi 2
    print("Hai si kece banget!")     # aksi true 2
elif nama == "mario":                # kondisi 3
    print("Hai humoris!")            # aksi true 3
else:
    print("Au ah, gak kenal!")       # aksi false (menangkap semua nama selain ucup, otong, mario)

print("ini adalah akhir dari program") # di luar blok percabangan (selalu dieksekusi)