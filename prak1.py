a = float(input("Masukkan angka pertama: "))
b = float(input("Masukkan angka kedua: "))
c = float(input("Masukkan angka ketiga: "))

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    larngest = b
elif c >= a and c >= b:
    larngest = c
else:
    print("tidak ada nilai terbesar")

print("angka terbesar adalah:", largest)