import datetime as dt # library phyton untuk sistem day/mont/years

# input 
input_tanggal = int(input("tanggal = "))
input_bulan = int(input("bulan = "))
input_tahun = int(input("tahun = "))

# command menyatakan tanggal
birth_User = dt.date(input_tahun, input_bulan, input_tanggal)
print(f"maka kamu lahir di tanggal {birth_User}")

# sistem perhitungan umur
hariini = dt.date.today()
umur = hariini - birth_User
umur = umur.days
umur //= 365
print (f"dengan umur {umur} tahun")

# Pernyataan Kondisi Umur
if umur >= 18 :
    print ("maka kamu sudah dewasa")
else :
    print ('maka kamu belum dewasa "DEKSS"')