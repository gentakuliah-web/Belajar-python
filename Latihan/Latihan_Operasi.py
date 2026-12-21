# tujuan: mengubah data celcius menjadi fahrenheit dan kelvin
''' 
    ===Rumus konversi suhu===
    1. Celcius ke Fahrenheit: F = (C * 9/5) + 32
    2. Celcius ke Kelvin: K = C + 273.15   
'''
#------------------------------------------------
Suhu_celcius = float(input("Masukkan suhu (celcius): "))

suhu_fahrenheit = (Suhu_celcius * 9/5) + 32
suhu_kelvin = Suhu_celcius + 273.15
print("===Hasil Konversi Suhu===")
print("Suhu dalam Fahrenheit adalah:", suhu_fahrenheit)
print("Suhu dalam Kelvin adalah:", suhu_kelvin)

print("\n======kondisi======")
if Suhu_celcius < 0:
    print("Suhu dibawah titik beku air")
else:
    print("Suhu diatas titik beku air")