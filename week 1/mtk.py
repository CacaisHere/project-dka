def isKabisat(tahun):
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True
    else:
        return False

# Contoh pemanggilan
tahun = 2028
print(f"Tahun {tahun} kabisat? {isKabisat(tahun)}")


def fibo(n):
    a=0
    b=1
    i=0
    for i in range(n):
     print(a, end=" ")
     a, b=b, a+b

angka = int(input("masukkan angka : "))
print(angka)
fibo(angka)